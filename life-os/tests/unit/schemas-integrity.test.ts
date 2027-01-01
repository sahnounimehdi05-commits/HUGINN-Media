import { describe, expect, it } from 'vitest';
import { TABLES } from '../../src/domain/registry';
import { checkIntegrity, type Dataset } from '../../src/domain/integrity';
import { migrateDataset, MigrationError } from '../../src/domain/migrations';
import { area, emptyDataset, event, goal, habit, habitLog, milestone, task } from './factories';

describe('schémas (§4.2)', () => {
  it('acceptent des enregistrements valides', () => {
    expect(TABLES.habits.schema.safeParse(habit()).success).toBe(true);
    expect(TABLES.tasks.schema.safeParse(task()).success).toBe(true);
    expect(TABLES.events.schema.safeParse(event()).success).toBe(true);
    expect(TABLES.milestones.schema.safeParse(milestone(goal().id as string, { attempts: [{ id: crypto.randomUUID(), session: 'Session A', date: null, outcome: 'failed', score: 8, scoreMax: 20 }] })).success).toBe(true);
  });
  it('refusent un champ inconnu (projectId, §4.5)', () => expect(TABLES.tasks.schema.safeParse(task({ projectId: crypto.randomUUID() })).success).toBe(false));
  it('refusent dates impossibles, NaN, statut inconnu', () => {
    expect(TABLES.habitLogs.schema.safeParse(habitLog(crypto.randomUUID(), '2026-02-30')).success).toBe(false);
    expect(TABLES.habitLogs.schema.safeParse(habitLog(crypto.randomUUID(), '2027-01-02', { value: NaN })).success).toBe(false);
    expect(TABLES.tasks.schema.safeParse(task({ status: 'peut-être' })).success).toBe(false);
  });
  it('validation des événements (§6.4)', () => {
    const ok = (o: object) => TABLES.events.schema.safeParse(event(o)).success;
    expect(ok({ end: '08:00' })).toBe(false);
    expect(ok({ end: '09:00' })).toBe(false);
    expect(ok({ start: '22:00', end: '02:00', endDate: '2027-05-13' })).toBe(true);
    expect(ok({ allDay: true, start: null, end: null })).toBe(true);
    expect(ok({ allDay: true })).toBe(false);
    expect(ok({ endDate: '2027-05-01' })).toBe(false);
    expect(ok({ timeZone: 'Mars/Olympus' })).toBe(false);
    expect(ok({ start: null })).toBe(false);
  });
  it('un bloc horaire exige une date planifiée', () => {
    expect(TABLES.tasks.schema.safeParse(task({ timeBlock: { start: '18:00', durationMin: 60 } })).success).toBe(false);
    expect(TABLES.tasks.schema.safeParse(task({ timeBlock: { start: '18:00', durationMin: 60 }, plannedDate: '2027-01-04' })).success).toBe(true);
  });
  it('seule une étape d\'examen a des tentatives', () => {
    const attempt = { id: crypto.randomUUID(), session: 'S', date: null, outcome: 'planned', score: null, scoreMax: null };
    expect(TABLES.milestones.schema.safeParse(milestone(crypto.randomUUID(), { kind: 'step', attempts: [attempt] })).success).toBe(false);
  });
});

describe('contrôle d\'intégrité (§4.7)', () => {
  const ds = () => emptyDataset() as unknown as Dataset;
  it('jeu cohérent : aucun problème', () => {
    const d = ds(); const h = habit(); d.habits.push(h); d.habitLogs.push(habitLog(h.id as string, '2027-01-02')); d.areas.push(area());
    expect(checkIntegrity(d)).toEqual([]);
  });
  it('référence orpheline', () => {
    const d = ds(); d.habitLogs.push(habitLog(crypto.randomUUID(), '2027-01-02'));
    expect(checkIntegrity(d)[0]!.message).toMatch(/orpheline/);
  });
  it('doublon [habitId+date], même si une ligne est supprimée', () => {
    const d = ds(); const h = habit(); d.habits.push(h);
    d.habitLogs.push(habitLog(h.id as string, '2027-01-02'), habitLog(h.id as string, '2027-01-02', { deletedAt: '2027-01-02T10:00:00.000Z' }));
    expect(checkIntegrity(d).some(i => /doublon/.test(i.message))).toBe(true);
  });
  it('domaine : le nom n\'est unique que parmi les éléments actifs', () => {
    const d = ds(); d.areas.push(area(), area({ deletedAt: '2027-01-02T10:00:00.000Z', deletionId: crypto.randomUUID() }));
    expect(checkIntegrity(d)).toEqual([]);
    d.areas.push(area({ name: 'santé ' }));
    expect(checkIntegrity(d).some(i => /doublon/.test(i.message))).toBe(true);
  });
  it('identifiant en double et enfant actif d\'un parent supprimé', () => {
    const d = ds(); const g = goal({ deletedAt: '2027-01-02T10:00:00.000Z', deletionId: crypto.randomUUID() }); d.goals.push(g);
    const m = milestone(g.id as string); d.milestones.push(m, { ...m });
    const msgs = checkIntegrity(d).map(i => i.message).join(' ; ');
    expect(msgs).toMatch(/double/);
    expect(msgs).toMatch(/parent supprimé/);
  });
  it('updatedAt antérieur à createdAt', () => {
    const d = ds(); d.areas.push(area({ updatedAt: '2026-01-01T00:00:00.000Z' }));
    expect(checkIntegrity(d)[0]!.message).toMatch(/updatedAt/);
  });
});

describe('migrations (§4.7)', () => {
  it('refuse une version future ou invalide', () => {
    expect(() => migrateDataset({}, 2)).toThrow(MigrationError);
    expect(() => migrateDataset({}, 0)).toThrow(MigrationError);
  });
  it('applique les migrations dans l\'ordre, sans modifier l\'original', () => {
    const src = { areas: [{ n: 1 }] };
    const out = migrateDataset(src, 1, 3, { 1: d => ({ ...d, step: [1] }), 2: d => ({ ...d, step: [...(d.step ?? []), 2] }) });
    expect(out.step).toEqual([1, 2]);
    expect(src).toEqual({ areas: [{ n: 1 }] });
  });
  it('signale une migration manquante', () => expect(() => migrateDataset({}, 1, 2, {})).toThrow(/manquante/));
});
