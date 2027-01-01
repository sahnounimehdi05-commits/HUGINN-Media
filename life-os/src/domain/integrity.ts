/**
 * Contrôle d'intégrité d'un jeu de données complet (CONCEPTION.md §4.7).
 * Fonction pure : elle SIGNALE, elle ne corrige rien.
 */
import { TABLES, TABLE_NAMES, type TableName } from './registry';
import { SettingsSchema, MetaSchema } from './schemas/system';

export type Dataset = Record<TableName, Record<string, unknown>[]> & { settings?: unknown[]; meta?: unknown[] };
export interface Issue { table: string; id?: string; message: string }

export function checkIntegrity(data: Dataset, opts: { maxIssues?: number } = {}): Issue[] {
  const max = opts.maxIssues ?? 200;
  const issues: Issue[] = [];
  const push = (i: Issue) => { if (issues.length < max) issues.push(i); };
  const byId = new Map<TableName, Map<string, Record<string, unknown>>>();

  for (const t of TABLE_NAMES) {
    const rows = data[t] ?? [];
    const map = new Map<string, Record<string, unknown>>();
    for (const r of rows) {
      const res = TABLES[t].schema.safeParse(r);
      const id = typeof r.id === 'string' ? r.id : undefined;
      if (!res.success) {
        const first = res.error.issues[0];
        push({ table: t, id, message: `invalide : ${first ? `${first.path.join('.') || 'enregistrement'} — ${first.message}` : 'format'}` });
        continue;
      }
      if (id && map.has(id)) push({ table: t, id, message: 'identifiant en double' });
      if (id) map.set(id, r);
    }
    byId.set(t, map);
  }

  // Identifiants uniques entre toutes les tables.
  const seen = new Map<string, TableName>();
  for (const t of TABLE_NAMES) for (const id of byId.get(t)!.keys()) {
    const other = seen.get(id);
    if (other && other !== t) push({ table: t, id, message: `identifiant déjà utilisé dans ${other}` });
    seen.set(id, t);
  }

  for (const t of TABLE_NAMES) {
    const spec = TABLES[t];
    const rows = [...byId.get(t)!.values()];
    if (spec.unique) {
      const keys = new Map<string, string>();
      for (const r of rows) {
        if (spec.unique.scope === 'active' && r.deletedAt) continue;
        const key = spec.unique.key(r);
        const dup = keys.get(key);
        if (dup) push({ table: t, id: r.id as string, message: `doublon de clé unique ${spec.unique.index} (${key}) avec ${dup}` });
        keys.set(key, r.id as string);
      }
    }
    for (const ref of spec.refs) {
      const targets = byId.get(ref.table)!;
      for (const r of rows) {
        const vals = ref.many ? (r[ref.field] as string[]) : [r[ref.field] as string | null];
        for (const v of vals) {
          if (v == null) continue;
          const target = targets.get(v);
          if (!target) { push({ table: t, id: r.id as string, message: `référence orpheline ${ref.field} → ${ref.table}/${v}` }); continue; }
          if (ref.kind === 'composition' && !r.deletedAt && target.deletedAt) {
            push({ table: t, id: r.id as string, message: `enfant actif d'un parent supprimé (${ref.table}/${v})` });
          }
        }
      }
    }
  }
  if (data.settings) for (const s of data.settings) { const r = SettingsSchema.safeParse(s); if (!r.success) push({ table: 'settings', message: 'réglages invalides' }); }
  if (data.meta) for (const m of data.meta) { const r = MetaSchema.safeParse(m); if (!r.success) push({ table: 'meta', message: 'métadonnées invalides' }); }
  return issues;
}
