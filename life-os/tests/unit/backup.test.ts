import { beforeEach, describe, expect, it } from 'vitest';
import { LifeOsDB } from '../../src/data/db';
import { Repo } from '../../src/data/repo';
import { applyBackupEvent, ensureInitialized, getSettings } from '../../src/data/settings';
import { buildExportFile, readAll } from '../../src/data/backup/exportFile';
import { applyImport, parseBackupText } from '../../src/data/backup/importFile';
import { canonicalize, sha256Hex } from '../../src/data/backup/canonical';
import { listSnapshots, restoreSnapshot } from '../../src/data/backup/snapshots';
import { writeAutoBackup, runAutoBackup, type DirHandle } from '../../src/data/backup/autoBackup';

let db: LifeOsDB;
let repo: Repo;
let tick = 0;
const clock = { now: () => new Date(Date.UTC(2027, 0, 1, 8, 0, tick++)) };

async function seed(r: Repo) {
  const a = await r.create('areas', { name: 'Études — DCG', colorToken: 'sage', icon: 'book', order: 0, archivedAt: null });
  const g = await r.create('goals', { title: 'Obtenir le DCG', horizon: 'long', status: 'active', areaId: a.id, startDate: '2027-01-01', targetDate: null, progressMode: 'milestones', metric: null, closedAt: null });
  const m = await r.create('milestones', { goalId: g.id, title: 'UE 1', dueDate: '2027-05-12', doneAt: null, order: 0, kind: 'exam', attempts: [{ id: crypto.randomUUID(), session: 'Session A', date: null, outcome: 'planned', score: null, scoreMax: null }] });
  const h = await r.create('habits', { title: 'Réviser', areaId: a.id, goalId: g.id, icon: 'x', colorToken: 'sage', order: 0, target: { kind: 'check' }, schedule: [{ from: '2027-01-01', frequency: { type: 'perWeek', count: 5 } }], startDate: '2027-01-01', archivedAt: null });
  await r.toggleHabitLog(h.id, '2027-01-02');
  await r.create('tasks', { title: 'Chapitre 3', status: 'todo', priority: 'high', plannedDate: '2027-01-03', dueDate: null, timeBlock: { start: '18:00', durationMin: 60 }, areaId: a.id, goalId: g.id, milestoneId: m.id, completedAt: null, order: 0, checklist: [] });
  const w = await r.create('measurements', { kind: 'weight', date: '2027-01-02', value: 82.4 });
  await r.softDelete('measurements', w.id); // la corbeille est exportée aussi
  return { a, g, m, h };
}
const freshDb = async () => { const d = new LifeOsDB(`test-${crypto.randomUUID()}`); await ensureInitialized(d, clock); return d; };
const dbChecksum = async (d: LifeOsDB) => { const all = await readAll(d); return sha256Hex(canonicalize({ ...all, settings: [], meta: [] })); };

beforeEach(async () => { db = await freshDb(); repo = new Repo(db, clock); await seed(repo); });

describe('export (§5.3)', () => {
  it('contient tout, corbeille comprise, avec empreinte valide', async () => {
    const { file, text, fileName } = await buildExportFile(db, clock);
    expect(fileName).toMatch(/^life-os-\d{4}-\d{2}-\d{2}-\d{4}\.json$/);
    expect(file.counts.measurements).toBe(1);
    expect(file.data.measurements[0]!.deletedAt).not.toBeNull();
    const parsed = await parseBackupText(text);
    expect(parsed.ok).toBe(true);
  });
  it('aller-retour export → import → export : mêmes données', async () => {
    const before = await dbChecksum(db);
    const { text } = await buildExportFile(db, clock);
    const other = await freshDb();
    const parsed = await parseBackupText(text);
    if (!parsed.ok) throw new Error(parsed.error);
    expect((await applyImport(other, parsed.data, { clock })).ok).toBe(true);
    expect(await dbChecksum(other)).toBe(before);
  });
});

describe('tests de corruption (§5.5) — base inchangée à chaque refus', () => {
  const expectRefused = async (text: string, re: RegExp) => {
    const r = await parseBackupText(text);
    expect(r.ok).toBe(false);
    if (!r.ok) expect(r.error + (r.details ?? []).join(' ')).toMatch(re);
  };
  const exported = async () => JSON.parse((await buildExportFile(db, clock)).text);
  const resign = async (f: { data: Record<string, unknown[]>; checksum: { value: string } }) => { f.checksum.value = await sha256Hex(canonicalize(f.data)); return JSON.stringify(f); };

  it('vide, tronqué, non JSON, mauvais format', async () => {
    const { text } = await buildExportFile(db, clock);
    await expectRefused('', /vide/);
    await expectRefused(text.slice(0, text.length / 2), /JSON valide/);
    await expectRefused('\x89PNG\r\n\x1a\n', /JSON valide/);
    await expectRefused(JSON.stringify({ format: 'autre', schemaVersion: 1, data: {} }), /format/);
    await expectRefused(JSON.stringify([1, 2]), /pas une sauvegarde/);
  });
  it('version absente ou future', async () => {
    const f = await exported();
    await expectRefused(JSON.stringify({ ...f, schemaVersion: undefined }), /Version/);
    await expectRefused(JSON.stringify({ ...f, schemaVersion: 99 }), /plus récente/);
  });
  it('empreinte incorrecte après modification d\'un caractère', async () => {
    const f = await exported();
    f.data.areas[0].name = 'Études — DCH';
    await expectRefused(JSON.stringify(f), /empreinte/);
    expect((await parseBackupText(JSON.stringify(f), { allowChecksumMismatch: true })).ok).toBe(true);
  });
  it('champ invalide (date impossible, NaN-like, statut inconnu) même ré-signé', async () => {
    const f = await exported();
    f.data.tasks[0].plannedDate = '2026-02-30';
    f.data.tasks[0].status = 'peut-être';
    await expectRefused(await resign(f), /invalides/);
  });
  it('champ inconnu (projectId) refusé', async () => {
    const f = await exported();
    f.data.tasks[0].projectId = crypto.randomUUID();
    await expectRefused(await resign(f), /invalides/);
  });
  it('id en double, doublon [habitId+date], référence orpheline', async () => {
    const f1 = await exported(); f1.data.areas.push({ ...f1.data.areas[0], name: 'Autre' });
    await expectRefused(await resign(f1), /double/);
    const f2 = await exported(); f2.data.habitLogs.push({ ...f2.data.habitLogs[0], id: crypto.randomUUID() });
    await expectRefused(await resign(f2), /doublon/);
    const f3 = await exported(); f3.data.habitLogs[0].habitId = crypto.randomUUID();
    await expectRefused(await resign(f3), /orpheline/);
  });
  it('fichier trop volumineux refusé avant analyse', async () => {
    await expectRefused('x'.repeat(50 * 1024 * 1024 + 1), /volumineux/);
  });
  it('panne simulée au milieu de l\'écriture : transaction annulée, base identique', async () => {
    const target = await freshDb();
    const tr = new Repo(target, clock);
    await tr.create('areas', { name: 'Existant', colorToken: 'sand', icon: 'x', order: 0, archivedAt: null });
    const before = await dbChecksum(target);
    const parsed = await parseBackupText((await buildExportFile(db, clock)).text);
    if (!parsed.ok) throw new Error(parsed.error);
    const res = await applyImport(target, parsed.data, { clock, failAfterTable: 'tasks' });
    expect(res.ok).toBe(false);
    expect(await dbChecksum(target)).toBe(before);
  });
  it('fichier d\'une version précédente : migré, valide, nombres conservés', async () => {
    const f = await exported();
    const migrations = { 1: (d: Record<string, unknown[]>) => d }; // migration de test 1 → 2 (identité)
    const r = await parseBackupText(JSON.stringify(f), { currentVersion: 2, migrations });
    expect(r.ok && r.preview.migratedFrom).toBe(1);
    if (r.ok) expect(r.preview.counts.tasks).toBe(1);
  });
});

describe('import : état de cet appareil conservé, instantanés', () => {
  it('garde l\'état de sauvegarde et l\'identifiant de l\'appareil cible', async () => {
    const target = await freshDb();
    const metaBefore = await target.meta.get('meta');
    await applyBackupEvent(target, { type: 'export-generated', verified: true, at: '2027-01-01T07:00:00.000Z' });
    const parsed = await parseBackupText((await buildExportFile(db, clock)).text);
    if (!parsed.ok) throw new Error(parsed.error);
    await applyImport(target, parsed.data, { clock });
    expect((await target.meta.get('meta'))!.deviceId).toBe(metaBefore!.deviceId);
    expect((await getSettings(target)).backup.lastExportGeneratedAt).toBe('2027-01-01T07:00:00.000Z');
  });
  it('un instantané est créé avant l\'import et permet de revenir en arrière', async () => {
    const target = await freshDb();
    await new Repo(target, clock).create('areas', { name: 'Avant', colorToken: 'sand', icon: 'x', order: 0, archivedAt: null });
    const before = await dbChecksum(target);
    const parsed = await parseBackupText((await buildExportFile(db, clock)).text);
    if (!parsed.ok) throw new Error(parsed.error);
    const res = await applyImport(target, parsed.data, { clock });
    expect(await dbChecksum(target)).not.toBe(before);
    const back = await restoreSnapshot(target, res.snapshotId!);
    expect(back.ok).toBe(true);
    expect(await dbChecksum(target)).toBe(before);
    expect((await listSnapshots(target)).length).toBeLessThanOrEqual(3);
  });
});

/** Faux dossier en mémoire, avec pannes paramétrables. */
function fakeDir(opts: { perm?: PermissionState; failWrite?: boolean; corrupt?: boolean } = {}) {
  const files = new Map<string, string>();
  const dir: DirHandle & { files: Map<string, string> } = {
    name: 'LifeOS-backups', files,
    queryPermission: async () => opts.perm ?? 'granted',
    requestPermission: async () => 'granted',
    getFileHandle: async (name: string) => ({
      createWritable: async () => {
        let buf = '';
        return {
          write: async (d: string) => { if (opts.failWrite) throw new Error('disque plein'); buf += d; },
          close: async () => { files.set(name, opts.corrupt ? buf.slice(0, 100) : buf); },
          abort: async () => undefined,
        };
      },
      getFile: async () => ({ text: async () => files.get(name) ?? '' }),
    }),
    removeEntry: async (name: string) => { files.delete(name); },
    keys: async function* () { yield* files.keys(); },
  };
  return dir;
}

describe('sauvegarde automatique dans un dossier (§5.2, §5.5)', () => {
  it('succès : fichier écrit, relu, vérifié → sauvegarde confirmée', async () => {
    const dir = fakeDir();
    const ev = await writeAutoBackup(db, dir, clock);
    expect(ev).toMatchObject({ type: 'auto-write', ok: true });
    expect(dir.files.size).toBe(1);
    const s = await applyBackupEvent(db, ev);
    expect([s.backup.confirmedVia, s.backup.changesSinceConfirmed]).toEqual(['auto-folder', 0]);
  });
  it.each([
    [{ perm: 'denied' as PermissionState }, 'permission-denied', 'needs-permission'],
    [{ perm: 'prompt' as PermissionState }, 'permission-expired', 'needs-permission'],
    [{ failWrite: true }, 'write-interrupted', 'error'],
    [{ corrupt: true }, 'verify-failed', 'error'],
  ])('échec %o → %s, rien de confirmé, aucun fichier laissé', async (o, error, status) => {
    const dir = fakeDir(o);
    const before = (await getSettings(db)).backup;
    const ev = await writeAutoBackup(db, dir, clock);
    expect(ev).toMatchObject({ ok: false, error });
    const s = await applyBackupEvent(db, ev);
    expect(s.backup.auto.status).toBe(status);
    expect(s.backup.lastBackupConfirmedAt).toBe(before.lastBackupConfirmedAt);
    expect(s.backup.changesSinceConfirmed).toBe(before.changesSinceConfirmed);
    expect(dir.files.size).toBe(0);
  });
  it('rotation : 14 copies au plus', async () => {
    const dir = fakeDir();
    for (let i = 0; i < 16; i++) { clock.now = (() => { const t = new Date(Date.UTC(2027, 0, 1 + i, 9)); return () => t; })(); await writeAutoBackup(db, dir, clock); }
    expect(dir.files.size).toBe(14);
  });
  it('sans dossier enregistré : rien n\'est tenté', async () => expect(await runAutoBackup(db, clock)).toBeNull());
});
