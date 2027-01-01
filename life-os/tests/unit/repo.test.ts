import { beforeEach, describe, expect, it } from 'vitest';
import { LifeOsDB } from '../../src/data/db';
import { Repo } from '../../src/data/repo';
import { ensureInitialized, getSettings } from '../../src/data/settings';
import { BrokenReference, UniqueConflict, ValidationFailed } from '../../src/data/errors';

let db: LifeOsDB;
let repo: Repo;
let tick = 0;
const clock = { now: () => new Date(Date.UTC(2027, 0, 1, 8, 0, tick++)) };

const areaIn = (name = 'Santé') => ({ name, colorToken: 'sage', icon: 'leaf', order: 0, archivedAt: null });
const habitIn = (o = {}) => ({ title: 'Marcher', areaId: null, goalId: null, icon: 'x', colorToken: 'sage', order: 0, target: { kind: 'check' }, schedule: [{ from: '2027-01-01', frequency: { type: 'daily' } }], startDate: '2027-01-01', archivedAt: null, ...o });
const goalIn = () => ({ title: 'Obtenir le DCG', horizon: 'long', status: 'active', areaId: null, startDate: '2027-01-01', targetDate: null, progressMode: 'milestones', metric: null, closedAt: null });
const msIn = (goalId: string, title = 'UE 1') => ({ goalId, title, dueDate: null, doneAt: null, order: 0, kind: 'exam', attempts: [] });
const taskIn = (o = {}) => ({ title: 'Réviser', status: 'todo', priority: 'normal', plannedDate: null, dueDate: null, timeBlock: null, areaId: null, goalId: null, milestoneId: null, completedAt: null, order: 0, checklist: [], ...o });

beforeEach(async () => {
  db = new LifeOsDB(`test-${crypto.randomUUID()}`);
  await ensureInitialized(db, clock);
  repo = new Repo(db, clock);
});

describe('écritures validées', () => {
  it('create horodate, refuse les champs gérés et les données invalides', async () => {
    const a = await repo.create('areas', areaIn());
    expect(a.createdAt).toBe(a.updatedAt);
    await expect(repo.create('areas', { ...areaIn('X'), id: 'forcé' })).rejects.toBeInstanceOf(ValidationFailed);
    await expect(repo.create('areas', { ...areaIn(''), })).rejects.toBeInstanceOf(ValidationFailed);
  });
  it('update garde createdAt et avance updatedAt', async () => {
    const a = await repo.create('areas', areaIn());
    const b = await repo.update('areas', a.id, { name: 'Santé & sport' });
    expect(b.createdAt).toBe(a.createdAt);
    expect(b.updatedAt > a.updatedAt).toBe(true);
  });
  it('référence vers un élément inexistant ou en corbeille refusée', async () => {
    await expect(repo.create('habits', habitIn({ areaId: crypto.randomUUID() }))).rejects.toBeInstanceOf(BrokenReference);
    const a = await repo.create('areas', areaIn());
    await repo.softDelete('areas', a.id);
    await expect(repo.create('habits', habitIn({ areaId: a.id }))).rejects.toBeInstanceOf(BrokenReference);
  });
  it('lien vers une étape dont l\'objectif est en corbeille refusé', async () => {
    const g = await repo.create('goals', goalIn());
    const m = await repo.create('milestones', msIn(g.id));
    await repo.softDelete('goals', g.id);
    await expect(repo.create('tasks', taskIn({ milestoneId: m.id }))).rejects.toBeInstanceOf(BrokenReference);
  });
  it('nom de domaine unique parmi les actifs seulement (sans casse)', async () => {
    const a = await repo.create('areas', areaIn('Études — DCG'));
    await expect(repo.create('areas', areaIn('études — dcg'))).rejects.toBeInstanceOf(UniqueConflict);
    await repo.softDelete('areas', a.id);
    await expect(repo.create('areas', areaIn('Études — DCG'))).resolves.toBeTruthy();
  });
  it('chaque écriture compte une modification pour la sauvegarde', async () => {
    const a = await repo.create('areas', areaIn());
    await repo.update('areas', a.id, { order: 1 });
    expect((await getSettings(db)).backup.changesSinceConfirmed).toBe(2);
  });
});

describe('corbeille (§4.6)', () => {
  it('suppression en cascade avec un seul deletionId, restauration exacte', async () => {
    const g = await repo.create('goals', goalIn());
    const m1 = await repo.create('milestones', msIn(g.id, 'UE 1'));
    const m2 = await repo.create('milestones', msIn(g.id, 'UE 2'));
    await repo.softDelete('milestones', m2.id);              // supprimée AVANT, séparément
    const del = await repo.softDelete('goals', g.id);
    expect((await repo.get('milestones', m1.id))!.deletionId).toBe(del);
    const trash = await repo.listTrash();
    expect(trash.map(t => t.table).sort()).toEqual(['goals', 'milestones']); // objectif + UE 2 ; UE 1 n'est pas listée seule
    await repo.restore(del);
    expect((await repo.get('goals', g.id))!.deletedAt).toBeNull();
    expect((await repo.get('milestones', m1.id))!.deletedAt).toBeNull();
    expect((await repo.get('milestones', m2.id))!.deletedAt).not.toBeNull();
  });
  it('association conservée pendant la corbeille, mise à null à la purge', async () => {
    const g = await repo.create('goals', goalIn());
    const t = await repo.create('tasks', taskIn({ goalId: g.id }));
    await repo.softDelete('goals', g.id);
    expect((await repo.get('tasks', t.id))!.goalId).toBe(g.id);
    await repo.purge('goals', g.id);
    expect((await repo.get('tasks', t.id))!.goalId).toBeNull();
    expect(await repo.get('goals', g.id)).toBeUndefined();
  });
  it('purge en cascade des enfants ; purge refusée hors corbeille', async () => {
    const h = await repo.create('habits', habitIn());
    const log = await repo.toggleHabitLog(h.id, '2027-01-02');
    await expect(repo.purge('habits', h.id)).rejects.toThrow(/corbeille/);
    await repo.softDelete('habits', h.id);
    await repo.purge('habits', h.id);
    expect(await repo.get('habitLogs', log.id)).toBeUndefined();
  });
  it('restaurer un domaine dont le nom est repris est refusé', async () => {
    const a = await repo.create('areas', areaIn());
    const del = await repo.softDelete('areas', a.id);
    await repo.create('areas', areaIn());
    await expect(repo.restore(del)).rejects.toBeInstanceOf(UniqueConflict);
  });
});

describe('unicité réelle IndexedDB (§4.3)', () => {
  it('HabitLog : cocher/décocher/recocher → une seule ligne, même id, hors corbeille', async () => {
    const h = await repo.create('habits', habitIn());
    const a = await repo.toggleHabitLog(h.id, '2027-01-02');
    const b = await repo.toggleHabitLog(h.id, '2027-01-02');
    expect(b.deletedAt).not.toBeNull();
    const c = await repo.toggleHabitLog(h.id, '2027-01-02');
    expect([c.id, c.deletedAt]).toEqual([a.id, null]);
    expect(await db.rows('habitLogs').count()).toBe(1);
    expect(await repo.listTrash()).toEqual([]);
  });
  it('l\'index unique de Dexie refuse un doublon même supprimé', async () => {
    const h = await repo.create('habits', habitIn());
    const log = await repo.toggleHabitLog(h.id, '2027-01-02');
    await repo.toggleHabitLog(h.id, '2027-01-02');
    await expect(db.rows('habitLogs').add({ ...log, id: crypto.randomUUID() })).rejects.toMatchObject({ name: 'ConstraintError' });
  });
  it('poids : choix obligatoire, remplacer garde la ligne, corbeille → restaurer ou remplacer, purge libère la clé', async () => {
    const w = (value: number) => ({ kind: 'weight', date: '2027-01-04', value });
    const first = await repo.upsertUnique('measurements', w(82.4));
    expect(first.action).toBe('created');
    expect((await repo.upsertUnique('measurements', w(82.1))).action).toBe('needs-choice');
    const rep = await repo.upsertUnique('measurements', w(82.1), 'replace');
    expect(rep).toMatchObject({ action: 'replaced', previous: { value: 82.4 }, row: { value: 82.1 } });
    const id = (rep as { row: { id: string } }).row.id;
    await repo.softDelete('measurements', id);
    expect(await repo.upsertUnique('measurements', w(81))).toMatchObject({ action: 'needs-choice', inTrash: true });
    expect(await repo.upsertUnique('measurements', w(81), 'restore')).toMatchObject({ action: 'restored', row: { value: 82.1, deletedAt: null } });
    await repo.softDelete('measurements', id);
    expect(await repo.upsertUnique('measurements', w(81), 'replace')).toMatchObject({ action: 'replaced', row: { id, value: 81, deletedAt: null } });
    await repo.softDelete('measurements', id);
    await repo.purge('measurements', id);
    const again = await repo.upsertUnique('measurements', w(80));
    expect(again.action).toBe('created');
    expect((again as { row: { id: string } }).row.id).not.toBe(id);
  });
});

describe('étape 2 : saisies d\'habitude et ordre', () => {
  it('setHabitLog : quantité mise à jour sur la même ligne, jour off, retrait hors corbeille', async () => {
    const h = await repo.create('habits', habitIn({ target: { kind: 'quantity', amount: 8, unit: 'verres' } }));
    const a = await repo.setHabitLog(h.id, '2027-01-02', { value: 3, status: 'done' });
    const b = await repo.setHabitLog(h.id, '2027-01-02', { value: 8, status: 'done' });
    expect([b.id, b.value]).toEqual([a.id, 8]);
    const off = await repo.setHabitLog(h.id, '2027-01-02', { value: 0, status: 'skipped' });
    expect(off.status).toBe('skipped');
    const cleared = await repo.setHabitLog(h.id, '2027-01-02', null);
    expect(cleared.deletedAt).not.toBeNull();
    expect(cleared.deletionId).toBeNull();
    expect(await repo.listTrash()).toEqual([]);
    expect(await db.rows('habitLogs').count()).toBe(1);
  });
  it('setHabitLog refuse une valeur négative ou une habitude inexistante', async () => {
    const h = await repo.create('habits', habitIn());
    await expect(repo.setHabitLog(h.id, '2027-01-02', { value: -1, status: 'done' })).rejects.toBeInstanceOf(ValidationFailed);
    await expect(repo.setHabitLog(crypto.randomUUID(), '2027-01-02', { value: 1, status: 'done' })).rejects.toBeInstanceOf(BrokenReference);
  });
  it('reorder applique l\'ordre donné en une seule modification', async () => {
    const x = await repo.create('habits', habitIn({ title: 'X', order: 0 }));
    const y = await repo.create('habits', habitIn({ title: 'Y', order: 1 }));
    const before = (await getSettings(db)).backup.changesSinceConfirmed;
    await repo.reorder('habits', [y.id, x.id]);
    expect([(await repo.get('habits', y.id))!.order, (await repo.get('habits', x.id))!.order]).toEqual([0, 1]);
    expect((await getSettings(db)).backup.changesSinceConfirmed).toBe(before + 1);
  });
});
