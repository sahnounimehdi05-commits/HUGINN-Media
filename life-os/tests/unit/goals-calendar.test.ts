import { describe, expect, it } from 'vitest';
import { examStatus, goalProgress, inDaysText, latestValue, metricText, upcomingDeadlines, type GoalLike } from '../../src/domain/goals';
import { addMonths, blockEnd, eventEnd, eventStart, monthGrid, occursOn, sortForDay, upcoming, wallTimeWarning, type EventLike } from '../../src/domain/calendar';

const d = (date: string, value: number, createdAt = '2027-01-01T00:00:00.000Z') => ({ date, value, createdAt });

describe('progression des objectifs (§4.4)', () => {
  const kg = { unit: 'kg', baseline: 96, target: 78, source: 'checkins' as const, decimals: 1 };
  const km = { unit: 'km', baseline: 0, target: 10, source: 'checkins' as const, decimals: 1 };
  it('textes dans les deux sens, hors plage, sans mesure', () => {
    expect(metricText(km, 6.5)).toBe('6,5 / 10 km');
    expect(metricText(kg, 90)).toBe('6 kg de chemin fait sur 18');
    expect(metricText(kg, 98)).toBe('2 kg au-dessus du point de départ');
    expect(metricText(km, -1)).toBe('1 km en dessous du point de départ');
    expect(metricText(kg, 76)).toBe('Cible dépassée de 2 kg');
    expect(metricText(kg, null)).toBe('Pas encore de mesure');
  });
  it('dernière mesure par date puis createdAt', () => {
    expect(latestValue([d('2027-01-03', 90), d('2027-01-05', 89, 'a'), d('2027-01-05', 88, 'b'), d('2027-01-04', 80)])).toBe(88);
    expect(latestValue([])).toBeNull();
  });
  const g = (o: Partial<GoalLike>): GoalLike => ({ progressMode: 'milestones', startDate: '2027-01-01', metric: null, ...o });
  it('mode étapes : faites ÷ total ; sans étape → null', () => {
    expect(goalProgress(g({}), { milestones: [{ doneAt: 'x' }, { doneAt: null }, { doneAt: null }, { doneAt: 'y' }], checkins: [], weights: [] })).toMatchObject({ ratio: 0.5, text: '2 étapes sur 4', reached: false });
    expect(goalProgress(g({}), { milestones: [], checkins: [], weights: [] }).ratio).toBeNull();
  });
  it('mode manuel : dernière estimation bornée', () => {
    expect(goalProgress(g({ progressMode: 'manual' }), { milestones: [], checkins: [d('2027-01-02', 40), d('2027-01-09', 130)], weights: [] })).toMatchObject({ ratio: 1, reached: true });
  });
  it('mode mesurable depuis le poids : seulement les pesées depuis le début de l\'objectif', () => {
    const w = g({ progressMode: 'metric', startDate: '2027-01-05', metric: { ...kg, source: 'weight' } });
    expect(goalProgress(w, { milestones: [], checkins: [], weights: [d('2027-01-01', 70)] }).ratio).toBeNull();
    expect(goalProgress(w, { milestones: [], checkins: [], weights: [d('2027-01-01', 70), d('2027-01-06', 90)] }).ratio).toBeCloseTo(1 / 3);
    expect(goalProgress(w, { milestones: [], checkins: [], weights: [d('2027-01-06', 78)] }).reached).toBe(true);
  });
});

describe('étapes d\'examen (§7.3)', () => {
  const a = (outcome: 'planned' | 'passed' | 'failed' | 'absent') => ({ outcome, date: null });
  it('statut dérivé', () => {
    expect(examStatus({ doneAt: null, attempts: [] })).toBe('todo');
    expect(examStatus({ doneAt: null, attempts: [a('failed'), a('planned')] })).toBe('planned');
    expect(examStatus({ doneAt: null, attempts: [a('planned'), a('absent')] })).toBe('retake');
    expect(examStatus({ doneAt: null, attempts: [a('passed')] })).toBe('todo'); // réussite : on PROPOSE de valider, rien d'automatique
    expect(examStatus({ doneAt: 'x', attempts: [a('failed')] })).toBe('validated');
  });
  it('échéances : objectifs actifs, non faites, d\'ici 30 jours, retards compris', () => {
    const ms = [
      { id: '1', goalId: 'g', dueDate: '2027-01-20', doneAt: null },
      { id: '2', goalId: 'g', dueDate: '2027-03-01', doneAt: null },
      { id: '3', goalId: 'g', dueDate: '2027-01-08', doneAt: 'x' },
      { id: '4', goalId: 'p', dueDate: '2027-01-09', doneAt: null },
      { id: '5', goalId: 'g', dueDate: '2027-01-02', doneAt: null },
      { id: '6', goalId: 'g', dueDate: null, doneAt: null },
    ];
    expect(upcomingDeadlines(ms, new Set(['g']), '2027-01-08').map(m => [m.id, m.inDays])).toEqual([['5', -6], ['1', 12]]);
    expect([inDaysText(0), inDaysText(1), inDaysText(12), inDaysText(-3)]).toEqual(['aujourd\'hui', 'demain', 'dans 12 jours', 'il y a 3 jours']);
  });
});

describe('calendrier (§6.2, §6.4)', () => {
  const ev = (o: Partial<EventLike>): EventLike => ({ date: '2027-05-12', allDay: false, start: '09:00', end: '13:00', endDate: null, timeZone: 'Europe/Paris', ...o });
  it('instants : heure normale, ambiguë (première), inexistante (décalée)', () => {
    expect(new Date(eventStart(ev({}))).toISOString()).toBe('2027-05-12T07:00:00.000Z');
    expect(new Date(eventStart(ev({ date: '2027-10-31', start: '02:30', end: null }))).toISOString()).toBe('2027-10-31T00:30:00.000Z');
    expect(new Date(eventStart(ev({ date: '2027-03-28', start: '02:30', end: null }))).toISOString()).toBe('2027-03-28T01:30:00.000Z');
    expect(wallTimeWarning('2027-03-28', '02:30', 'Europe/Paris')).toMatch(/n'existe pas/);
    expect(wallTimeWarning('2027-03-29', '02:30', 'Europe/Paris')).toBeNull();
  });
  it('fin : toute la journée, plusieurs jours, sans heure de fin', () => {
    expect(new Date(eventEnd(ev({ allDay: true, start: null, end: null, endDate: '2027-05-13' }))).toISOString()).toBe('2027-05-13T22:00:00.000Z');
    expect(eventEnd(ev({ end: null })) - eventStart(ev({ end: null }))).toBe(3_600_000);
  });
  it('à venir : par instant réel, terminés exclus, fuseaux différents', () => {
    const now = Date.parse('2027-05-12T08:00:00Z');
    const list = [ev({ start: '07:00', end: '09:00' }), ev({ start: '11:00', end: null }), ev({ start: '10:00', end: null, timeZone: 'America/New_York' }), ev({ date: '2027-05-11' })];
    expect(upcoming(list, now).map(e => `${e.start}@${e.timeZone}`)).toEqual(['11:00@Europe/Paris', '10:00@America/New_York']); // 07:00–09:00 à Paris = fini à 07:00Z
  });
  it('plusieurs jours, tri du jour, grille du mois, créneau', () => {
    expect(occursOn(ev({ endDate: '2027-05-14' }), '2027-05-13')).toBe(true);
    expect(occursOn(ev({}), '2027-05-13')).toBe(false);
    expect(sortForDay([ev({ start: '14:00' }), ev({ allDay: true, start: null, end: null }), ev({ start: '08:00' })]).map(e => e.start)).toEqual([null, '08:00', '14:00']);
    const g = monthGrid('2027-02-10', 1);
    expect([g.length, g[0]![0], g.at(-1)![6]]).toEqual([4, '2027-02-01', '2027-02-28']);
    expect(monthGrid('2027-05-10', 1).length).toBe(6);
    expect(addMonths('2027-12-15', 1)).toBe('2028-01-01');
    expect(blockEnd('23:30', 60)).toEqual({ time: '00:30', nextDay: true });
  });
});
