import { describe, expect, it } from 'vitest';
import { addDays, isValidLocalDate, isoWeekday, logicalDate, weekStart } from '../../src/domain/dates';
import { resolveWallTime, wallOf } from '../../src/domain/timezones';
import { buildSleepLog } from '../../src/domain/sleep';

describe('date logique (§6.1)', () => {
  it.each([
    ['2026-12-22', '01:59', 0, '2026-12-22'], ['2026-12-22', '01:59', 2, '2026-12-21'], ['2026-12-22', '02:00', 2, '2026-12-22'],
    ['2026-12-22', '02:00', 4, '2026-12-21'], ['2026-12-21', '23:59', 0, '2026-12-21'], ['2026-12-22', '00:00', 0, '2026-12-22'],
    ['2027-01-01', '01:00', 4, '2026-12-31'],
  ])('%s %s (début %ih) → %s', (date, time, start, expected) => expect(logicalDate({ date, time }, start)).toBe(expected));
});

describe('calendrier', () => {
  it('addDays traverse les changements d\'heure et février', () => {
    expect(addDays('2027-03-27', 2)).toBe('2027-03-29');
    expect(addDays('2027-10-30', 2)).toBe('2027-11-01');
    expect(addDays('2028-02-28', 1)).toBe('2028-02-29');
    expect(addDays('2027-02-28', 1)).toBe('2027-03-01');
  });
  it('début de semaine lundi ou dimanche', () => {
    expect(weekStart('2027-01-10', 1)).toBe('2027-01-04');
    expect(weekStart('2027-01-10', 7)).toBe('2027-01-10');
    expect(isoWeekday('2027-01-10')).toBe(7);
  });
  it('refuse les dates impossibles', () => {
    expect(isValidLocalDate('2026-02-30')).toBe(false);
    expect(isValidLocalDate('2027-13-01')).toBe(false);
    expect(isValidLocalDate('2028-02-29')).toBe(true);
    expect(isValidLocalDate('27-01-01')).toBe(false);
  });
});

describe('heures ambiguës et inexistantes (§6.4)', () => {
  it('Paris : 02:30 inexistante au printemps, suggestion 03:30', () => {
    const r = resolveWallTime('2027-03-28', '02:30', 'Europe/Paris');
    expect(r.status).toBe('nonexistent');
    if (r.status === 'nonexistent') expect(r.suggestion).toEqual({ date: '2027-03-28', time: '03:30' });
  });
  it('Paris : 02:30 ambiguë en automne, deux instants ordonnés', () => {
    const r = resolveWallTime('2027-10-31', '02:30', 'Europe/Paris');
    expect(r.status).toBe('ambiguous');
    expect(r.instants.map(t => new Date(t).toISOString())).toEqual(['2027-10-31T00:30:00.000Z', '2027-10-31T01:30:00.000Z']);
  });
  it('New York et Auckland', () => {
    expect(resolveWallTime('2027-03-14', '02:30', 'America/New_York').status).toBe('nonexistent');
    expect(resolveWallTime('2027-11-07', '01:30', 'America/New_York').status).toBe('ambiguous');
    expect(resolveWallTime('2027-09-26', '02:30', 'Pacific/Auckland').status).toBe('nonexistent');
    expect(resolveWallTime('2027-04-04', '02:30', 'Pacific/Auckland').status).toBe('ambiguous');
  });
  it('aller-retour instant ↔ heure murale', () => {
    const r = resolveWallTime('2026-12-21', '23:30', 'Europe/Paris');
    expect(wallOf(r.instants[0]!, 'Europe/Paris')).toEqual({ date: '2026-12-21', time: '23:30' });
  });
});

describe('sommeil (§4.2)', () => {
  const sleep = (bd: string, bt: string, wd: string, wt: string, extra = {}) =>
    buildSleepLog({ bed: { date: bd, time: bt }, wake: { date: wd, time: wt }, timeZone: 'Europe/Paris', ...extra });
  const minutes = (r: ReturnType<typeof sleep>) => (r.ok ? r.record.durationMin : NaN);
  it('durées normale, heure d\'été, heure d\'hiver', () => {
    expect(minutes(sleep('2027-01-09', '23:00', '2027-01-10', '07:00'))).toBe(480);
    expect(minutes(sleep('2027-03-27', '23:00', '2027-03-28', '07:00'))).toBe(420);
    expect(minutes(sleep('2027-10-30', '23:00', '2027-10-31', '07:00'))).toBe(540);
  });
  it('coucher ambigu : précision demandée, puis les deux choix', () => {
    expect(sleep('2027-10-31', '02:30', '2027-10-31', '07:00')).toMatchObject({ ok: false, needsChoice: 'bed' });
    expect(minutes(sleep('2027-10-31', '02:30', '2027-10-31', '07:00', { bedChoice: 'earlier' }))).toBe(330);
    expect(minutes(sleep('2027-10-31', '02:30', '2027-10-31', '07:00', { bedChoice: 'later' }))).toBe(270);
  });
  it('coucher inexistant refusé avec suggestion', () => {
    expect(sleep('2027-03-28', '02:30', '2027-03-28', '08:00')).toMatchObject({ ok: false, suggestion: { time: '03:30' } });
  });
  it('stocke des instants UTC et la date civile du réveil', () => {
    const r = sleep('2027-01-09', '23:00', '2027-01-10', '07:00');
    expect(r).toMatchObject({ ok: true, record: { bedtimeAt: '2027-01-09T22:00:00.000Z', wakeAt: '2027-01-10T06:00:00.000Z', date: '2027-01-10' } });
  });
  it('bornes', () => {
    expect(sleep('2027-01-10', '07:00', '2027-01-10', '06:00').ok).toBe(false);
    expect(sleep('2027-01-09', '08:00', '2027-01-10', '07:00').ok).toBe(false);
  });
});

describe('voyage (§6.5)', () => {
  it('Los Angeles → Auckland saute le 22/12', () => {
    const dep = resolveWallTime('2026-12-21', '22:00', 'America/Los_Angeles').instants[0]!;
    expect(wallOf(dep + 13 * 3_600_000, 'Pacific/Auckland').date).toBe('2026-12-23');
  });
  it('Auckland → Los Angeles fait vivre deux fois le 23/12', () => {
    const dep = resolveWallTime('2026-12-23', '19:00', 'Pacific/Auckland').instants[0]!;
    expect(wallOf(dep + 12 * 3_600_000, 'America/Los_Angeles').date).toBe('2026-12-23');
  });
});
