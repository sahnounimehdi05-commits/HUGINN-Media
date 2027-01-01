import { describe, expect, it } from 'vitest';
import { dayProgress, habitDay, plantStage, postponeTo, taskBuckets, type TaskLike } from '../../src/domain/daily';
import { describeFrequency, withScheduleChange, type HabitRule, type LogsByDate } from '../../src/domain/habits';

const rule = (frequency: HabitRule['schedule'][0]['frequency'], o: Partial<HabitRule> = {}): HabitRule => ({ startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency }], ...o });
const done = (...ds: string[]): LogsByDate => Object.fromEntries(ds.map(d => [d, { value: 1, status: 'done' as const }]));

describe('état du jour d\'une habitude', () => {
  it('quotidienne : à faire, faite, jour off', () => {
    expect(habitDay(rule({ type: 'daily' }), {}, '2027-01-06').state).toBe('pending');
    expect(habitDay(rule({ type: 'daily' }), done('2027-01-06'), '2027-01-06').state).toBe('done');
    expect(habitDay(rule({ type: 'daily' }), { '2027-01-06': { value: 0, status: 'skipped' } }, '2027-01-06').state).toBe('off');
  });
  it('quantité : partielle sous la cible, faite à la cible', () => {
    const q = rule({ type: 'daily' }, { target: { kind: 'quantity', amount: 8, unit: 'verres' } });
    expect(habitDay(q, { '2027-01-06': { value: 5, status: 'done' } }, '2027-01-06')).toMatchObject({ state: 'partial', value: 5 });
    expect(habitDay(q, { '2027-01-06': { value: 8, status: 'done' } }, '2027-01-06').state).toBe('done');
  });
  it('jours précis : repos les autres jours, mais une réussite compte', () => {
    const wd = rule({ type: 'weekdays', days: [1, 3, 5] });
    expect(habitDay(wd, {}, '2027-01-05').state).toBe('rest');    // mardi
    expect(habitDay(wd, {}, '2027-01-06').state).toBe('pending'); // mercredi
    expect(habitDay(wd, done('2027-01-05'), '2027-01-05').state).toBe('done');
  });
  it('X par semaine : compteur de période, repos une fois la cible atteinte', () => {
    const pw = rule({ type: 'perWeek', count: 2 });
    expect(habitDay(pw, done('2027-01-04'), '2027-01-06')).toMatchObject({ state: 'pending', period: { done: 1, target: 2, kind: 'week' } });
    expect(habitDay(pw, done('2027-01-04', '2027-01-05'), '2027-01-06')).toMatchObject({ state: 'rest', period: { done: 2, target: 2 } });
    expect(habitDay(pw, done('2027-01-04', '2027-01-05', '2027-01-06'), '2027-01-06').state).toBe('done');
  });
  it('avant le début ou après l\'archivage : inactive', () => {
    expect(habitDay(rule({ type: 'daily' }), {}, '2027-01-03').state).toBe('inactive');
    expect(habitDay(rule({ type: 'daily' }, { archivedDate: '2027-01-05' }), {}, '2027-01-06').state).toBe('inactive');
  });
  it('utilise la fréquence en vigueur à la date', () => {
    const h = rule({ type: 'daily' }, { schedule: [{ from: '2027-01-04', frequency: { type: 'daily' } }, { from: '2027-01-11', frequency: { type: 'weekdays', days: [1] } }] });
    expect(habitDay(h, {}, '2027-01-05').state).toBe('pending');
    expect(habitDay(h, {}, '2027-01-12').state).toBe('rest');
  });
  it('progression en mots : seules les habitudes attendues comptent', () => {
    expect(dayProgress([{ state: 'done', value: 1 }, { state: 'pending', value: 0 }, { state: 'rest', value: 0 }, { state: 'off', value: 0 }, { state: 'partial', value: 2 }])).toEqual({ done: 1, expected: 3 });
  });
});

describe('plante', () => {
  it.each([[0, 'Graine'], [1, 'Pousse'], [9, 'Pousse'], [10, 'Jeune plant'], [30, 'Plante'], [75, 'En fleurs'], [500, 'En fleurs']])('%i jours réussis → %s', (n, label) => expect(plantStage(n).label).toBe(label));
  it('prochain palier', () => { expect(plantStage(12).next).toBe(30); expect(plantStage(80).next).toBeNull(); });
});

describe('changement de fréquence', () => {
  const s = [{ from: '2027-01-04', frequency: { type: 'perWeek' as const, count: 3 } }];
  it('ajoute une version datée, garde les précédentes', () => {
    expect(withScheduleChange(s, '2027-01-13', { type: 'daily' })).toEqual([...s, { from: '2027-01-13', frequency: { type: 'daily' } }]);
  });
  it('remplace les versions à partir de la même date ; identique → inchangé', () => {
    const two = withScheduleChange(s, '2027-01-13', { type: 'daily' });
    expect(withScheduleChange(two, '2027-01-13', { type: 'perWeek', count: 5 })).toEqual([...s, { from: '2027-01-13', frequency: { type: 'perWeek', count: 5 } }]);
    expect(withScheduleChange(s, '2027-01-20', { type: 'perWeek', count: 3 })).toEqual(s);
  });
  it('descriptions', () => {
    expect(describeFrequency({ type: 'weekdays', days: [5, 1, 3] })).toBe('lun, mer, ven');
    expect(describeFrequency({ type: 'perMonth', count: 10 })).toBe('10 fois par mois');
  });
});

describe('tâches du jour (§6.2)', () => {
  const t = (id: string, o: Partial<TaskLike>): TaskLike => ({ id, status: 'todo', plannedDate: null, dueDate: null, priority: 'normal', order: 0, completedAt: null, ...o });
  const tasks = [
    t('a', { plannedDate: '2027-01-06' }),
    t('b', { plannedDate: '2027-01-05' }),                          // reste d'hier
    t('c', { dueDate: '2027-01-06' }),                              // due aujourd'hui, sans date prévue
    t('d', { plannedDate: '2027-01-07', dueDate: '2027-01-05' }),   // en retard, prévue demain
    t('e', { plannedDate: '2027-01-05', status: 'done', completedAt: 'x' }), // faite aujourd'hui
    t('f', { plannedDate: '2027-01-06', priority: 'high' }),
    t('g', { plannedDate: '2027-01-06', status: 'cancelled' }),
  ];
  const b = taskBuckets(tasks, '2027-01-06', x => x.id === 'e');
  it('répartition', () => {
    expect(b.today.map(x => x.id)).toEqual(['f', 'a', 'c', 'e']);
    expect(b.leftover.map(x => x.id)).toEqual(['b']);
    expect([...b.overdue]).toEqual(['d']);
  });
  it('report', () => {
    expect(postponeTo('2027-01-31', 'tomorrow')).toBe('2027-02-01');
    expect(postponeTo('2027-01-06', 'next-week')).toBe('2027-01-13');
  });
});
