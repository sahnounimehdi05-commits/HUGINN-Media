/**
 * Dépôt générique : TOUTE écriture passe par ici (CONCEPTION.md §3, §4).
 * - validation Zod, références, unicité, dans une transaction unique ;
 * - horodatage (createdAt immuable, updatedAt à chaque écriture) ;
 * - suppression douce avec deletionId, restauration, purge en cascade ;
 * - comptage des modifications pour l'indicateur de sauvegarde (§5.2).
 */
import type { z } from 'zod';
import { BASE_KEYS } from '../domain/schemas/common';
import { TABLES, TABLE_NAMES, associationsTo, compositionChildren, type TableName } from '../domain/registry';
import { backupReducer } from '../domain/backupState';
import { LifeOsDB, type Row } from './db';
import { newId, systemClock, type Clock } from './clock';
import { BrokenReference, NotFound, UniqueConflict, ValidationFailed } from './errors';

type Input = Record<string, unknown>;

function validate(table: TableName, rec: Input): Row {
  const res = (TABLES[table].schema as z.ZodType).safeParse(rec);
  if (!res.success) throw new ValidationFailed(res.error.issues.map(i => ({ path: i.path.join('.'), message: i.message })));
  return res.data as Row;
}

export class Repo {
  constructor(readonly db: LifeOsDB, readonly clock: Clock = systemClock) {}

  private nowIso() { return this.clock.now().toISOString(); }
  private allTables() { return [...TABLE_NAMES.map(t => this.db.table(t)), this.db.settings]; }

  /** Incrémente le compteur « modifications depuis la dernière sauvegarde confirmée ». À appeler DANS la transaction. */
  private async countChange(n = 1) {
    const s = await this.db.settings.get('settings');
    if (!s) return;
    await this.db.settings.put({ ...s, backup: backupReducer(s.backup, { type: 'change', count: n }) });
  }

  private async checkRefs(table: TableName, rec: Row) {
    for (const ref of TABLES[table].refs) {
      const vals = ref.many ? ((rec[ref.field] as string[]) ?? []) : [rec[ref.field] as string | null];
      for (const v of vals) {
        if (v == null) continue;
        const target = await this.db.rows(ref.table).get(v);
        if (!target || target.deletedAt) throw new BrokenReference(`${TABLES[table].label} : la cible ${TABLES[ref.table].label.toLowerCase()} n'existe pas ou est dans la corbeille.`);
        if (ref.table === 'milestones') {
          const goal = await this.db.rows('goals').get(target.goalId as string);
          if (!goal || goal.deletedAt) throw new BrokenReference('L\'objectif de cette étape est dans la corbeille.');
        }
      }
    }
  }

  private async checkActiveUnique(table: TableName, rec: Row) {
    const u = TABLES[table].unique;
    if (!u) return;
    const key = u.key(rec);
    const rows = await this.db.rows(table).toArray();
    const clash = rows.find(r => r.id !== rec.id && u.key(r) === key && (u.scope === 'all' || !r.deletedAt));
    if (clash) throw new UniqueConflict(`${TABLES[table].label} : un élément identique existe déjà${clash.deletedAt ? ' dans la corbeille' : ''}.`, clash);
  }

  async get(table: TableName, id: string): Promise<Row | undefined> { return this.db.rows(table).get(id); }
  async listActive(table: TableName): Promise<Row[]> { return (await this.db.rows(table).toArray()).filter(r => !r.deletedAt); }

  async create(table: TableName, input: Input): Promise<Row> {
    for (const k of BASE_KEYS) if (k in input) throw new ValidationFailed([{ path: k, message: 'champ géré par l\'application' }]);
    const at = this.nowIso();
    const rec = validate(table, { ...input, id: newId(), createdAt: at, updatedAt: at, deletedAt: null, deletionId: null });
    return this.db.transaction('rw', this.allTables(), async () => {
      await this.checkRefs(table, rec);
      await this.checkActiveUnique(table, rec);
      await this.db.rows(table).add(rec);
      await this.countChange();
      return rec;
    });
  }

  async update(table: TableName, id: string, patch: Input): Promise<Row> {
    for (const k of BASE_KEYS) if (k in patch) throw new ValidationFailed([{ path: k, message: 'champ géré par l\'application' }]);
    return this.db.transaction('rw', this.allTables(), async () => {
      const cur = await this.db.rows(table).get(id);
      if (!cur || cur.deletedAt) throw new NotFound(`${TABLES[table].label} introuvable.`);
      const rec = validate(table, { ...cur, ...patch, updatedAt: this.nowIso() });
      await this.checkRefs(table, rec);
      await this.checkActiveUnique(table, rec);
      await this.db.rows(table).put(rec);
      await this.countChange();
      return rec;
    });
  }

  /** Suppression douce : le parent et ses enfants actifs (composition) reçoivent le même deletionId. */
  async softDelete(table: TableName, id: string): Promise<string> {
    return this.db.transaction('rw', this.allTables(), async () => {
      const cur = await this.db.rows(table).get(id);
      if (!cur || cur.deletedAt) throw new NotFound(`${TABLES[table].label} introuvable.`);
      const deletionId = newId();
      const at = this.nowIso();
      let n = 0;
      const mark = async (t: TableName, row: Row) => {
        await this.db.rows(t).put({ ...row, deletedAt: at, deletionId, updatedAt: at });
        n++;
        for (const child of compositionChildren(t)) {
          const kids = await this.db.rows(child.table).where(child.field).equals(row.id).toArray();
          for (const k of kids) if (!k.deletedAt) await mark(child.table, k);
        }
      };
      await mark(table, cur);
      await this.countChange(n);
      return deletionId;
    });
  }

  /** Restaure tout ce qui a été supprimé par la même opération. */
  async restore(deletionId: string): Promise<number> {
    return this.db.transaction('rw', this.allTables(), async () => {
      const at = this.nowIso();
      let n = 0;
      for (const t of TABLE_NAMES) {
        const rows = (await this.db.rows(t).toArray()).filter(r => r.deletionId === deletionId);
        for (const r of rows) {
          const restored = { ...r, deletedAt: null, deletionId: null, updatedAt: at };
          await this.checkActiveUnique(t, restored);
          await this.db.rows(t).put(restored);
          n++;
        }
      }
      if (n === 0) throw new NotFound('Rien à restaurer.');
      await this.countChange(n);
      return n;
    });
  }

  /** Suppression DÉFINITIVE d'un élément en corbeille : cascade des enfants, mise à null des associations. */
  async purge(table: TableName, id: string): Promise<void> {
    await this.db.transaction('rw', this.allTables(), async () => {
      const cur = await this.db.rows(table).get(id);
      if (!cur) throw new NotFound(`${TABLES[table].label} introuvable.`);
      if (!cur.deletedAt) throw new NotFound('Seul un élément de la corbeille peut être supprimé définitivement.');
      await this.purgeRow(table, cur);
      await this.countChange();
    });
  }

  private async purgeRow(table: TableName, row: Row): Promise<void> {
    for (const child of compositionChildren(table)) {
      const kids = await this.db.rows(child.table).where(child.field).equals(row.id).toArray();
      for (const k of kids) await this.purgeRow(child.table, k);
    }
    const at = this.nowIso();
    for (const a of associationsTo(table)) {
      const holders = (await this.db.rows(a.table).toArray()).filter(r => (a.many ? (r[a.field] as string[]).includes(row.id) : r[a.field] === row.id));
      for (const h of holders) {
        const value = a.many ? (h[a.field] as string[]).filter(v => v !== row.id) : null;
        await this.db.rows(a.table).put({ ...h, [a.field]: value, updatedAt: at });
      }
    }
    await this.db.rows(table).delete(row.id);
  }

  /** Éléments de premier niveau de la corbeille (un enfant supprimé avec son parent n'est pas listé seul). */
  async listTrash(): Promise<{ table: TableName; row: Row }[]> {
    const out: { table: TableName; row: Row }[] = [];
    for (const t of TABLE_NAMES) {
      if (!TABLES[t].trashable) continue;
      for (const r of await this.db.rows(t).toArray()) {
        if (!r.deletionId) continue;
        const parentRef = TABLES[t].refs.find(ref => ref.kind === 'composition');
        if (parentRef) {
          const parent = await this.db.rows(parentRef.table).get(r[parentRef.field] as string);
          if (parent?.deletionId === r.deletionId) continue;
        }
        out.push({ table: t, row: r });
      }
    }
    return out.sort((a, b) => (a.row.deletedAt! < b.row.deletedAt! ? 1 : -1));
  }

  async emptyTrash(): Promise<number> {
    const items = await this.listTrash();
    for (const it of items) await this.purge(it.table, it.row.id);
    return items.length;
  }

  /**
   * Saisie unique par clé (poids, nuit, bilan) selon §4.3. `choice` est obligatoire si une ligne existe déjà :
   * active → 'replace' | 'cancel' ; en corbeille → 'restore' | 'replace'.
   */
  async upsertUnique(table: TableName, fields: Input, choice?: 'replace' | 'cancel' | 'restore') {
    const u = TABLES[table].unique;
    if (!u || u.scope !== 'all') throw new Error(`${table} n'a pas de clé unique réelle`);
    const key = u.key(fields);
    const existing = (await this.db.rows(table).toArray()).find(r => u.key(r) === key);
    if (!existing) return { action: 'created' as const, row: await this.create(table, fields) };
    if (!choice) return { action: 'needs-choice' as const, existing, inTrash: !!existing.deletedAt };
    if (choice === 'cancel') return { action: 'cancelled' as const, row: existing };
    if (choice === 'restore') {
      if (!existing.deletionId) throw new NotFound('Rien à restaurer.');
      await this.restore(existing.deletionId);
      return { action: 'restored' as const, row: (await this.get(table, existing.id))! };
    }
    return this.db.transaction('rw', this.allTables(), async () => {
      const rec = validate(table, { ...existing, ...fields, deletedAt: null, deletionId: null, updatedAt: this.nowIso() });
      await this.checkRefs(table, rec);
      await this.db.rows(table).put(rec);
      await this.countChange();
      return { action: 'replaced' as const, row: rec, previous: existing };
    });
  }

  /**
   * HabitLog : une seule ligne par [habitId+date], toujours réutilisée (§4.3).
   * `null` retire la saisie : la ligne est marquée supprimée SANS passer par la corbeille (ce n'est pas une suppression visible).
   */
  async setHabitLog(habitId: string, date: string, entry: { value: number; status: 'done' | 'skipped'; note?: string } | null): Promise<Row> {
    return this.db.transaction('rw', this.allTables(), async () => {
      const at = this.nowIso();
      const ex = await this.db.rows('habitLogs').where('[habitId+date]').equals([habitId, date]).first();
      let rec: Row;
      if (!entry) {
        if (!ex || ex.deletedAt) return ex ?? (undefined as unknown as Row);
        rec = validate('habitLogs', { ...ex, deletedAt: at, deletionId: null, updatedAt: at });
      } else if (!ex) {
        rec = validate('habitLogs', { id: newId(), createdAt: at, updatedAt: at, deletedAt: null, deletionId: null, habitId, date, ...entry });
      } else {
        rec = validate('habitLogs', { ...ex, ...entry, deletedAt: null, deletionId: null, updatedAt: at });
      }
      await this.checkRefs('habitLogs', rec);
      await this.db.rows('habitLogs').put(rec);
      await this.countChange();
      return rec;
    });
  }

  /** Cocher / décocher une habitude oui-non. */
  async toggleHabitLog(habitId: string, date: string, value = 1): Promise<Row> {
    const ex = await this.db.rows('habitLogs').where('[habitId+date]').equals([habitId, date]).first();
    const active = ex && !ex.deletedAt && ex.status === 'done';
    return this.setHabitLog(habitId, date, active ? null : { value, status: 'done' });
  }

  /** Réordonne les éléments d'une table (champ `order`) en une transaction, sans compter N modifications. */
  async reorder(table: TableName, ids: string[]): Promise<void> {
    await this.db.transaction('rw', this.allTables(), async () => {
      const at = this.nowIso();
      for (const [i, id] of ids.entries()) {
        const r = await this.db.rows(table).get(id);
        if (r && r.order !== i) await this.db.rows(table).put(validate(table, { ...r, order: i, updatedAt: at }));
      }
      await this.countChange();
    });
  }
}
