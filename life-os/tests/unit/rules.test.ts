import { describe, expect, it } from 'vitest';
import { metricProgress } from '../../src/domain/goals';
import { habitSegments, habitStats, type HabitRule, type LogsByDate } from '../../src/domain/habits';
import { autoBackupDue, backupReducer, backupReminderDue, initialBackupState, type BackupEvent } from '../../src/domain/backupState';

describe('progression des objectifs (§4.4)', () => {
  it('monte et descend avec la même formule', () => {
    expect(metricProgress({ baseline: 0, target: 10 }, 6.5).raw).toBeCloseTo(0.65);
    expect(metricProgress({ baseline: 96, target: 78 }, 90).raw).toBeCloseTo(1 / 3);
  });
  it('hors plage et cible atteinte', () => {
    expect(metricProgress({ baseline: 96, target: 78 }, 98)).toMatchObject({ display: 0, state: 'behind-start' });
    expect(metricProgress({ baseline: 96, target: 78 }, 76)).toMatchObject({ display: 1, state: 'beyond' });
    expect(metricProgress({ baseline: 96, target: 78 }, 78).state).toBe('reached');
  });
  it('aucune mesure → null, jamais 0 %', () => expect(metricProgress({ baseline: 96, target: 78 }, null).display).toBeNull());
  it('baseline = target refusé', () => expect(() => metricProgress({ baseline: 80, target: 80 }, 80)).toThrow());
});

const done = (...ds: string[]): LogsByDate => Object.fromEntries(ds.map(d => [d, { value: 1, status: 'done' as const }]));
const off = (...ds: string[]): LogsByDate => Object.fromEntries(ds.map(d => [d, { value: 0, status: 'skipped' as const }]));
const daily: HabitRule = { startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency: { type: 'daily' } }] };
const perWeek = (startDate: string, count = 3): HabitRule => ({ startDate, target: { kind: 'check' }, schedule: [{ from: startDate, frequency: { type: 'perWeek', count } }] });

describe('fréquences d\'habitudes (§4.8)', () => {
  it('jour off neutre, jour en cours non compté', () => {
    const s = habitStats(daily, { ...done('2027-01-04', '2027-01-05', '2027-01-07', '2027-01-08', '2027-01-09'), ...off('2027-01-06') }, '2027-01-10');
    expect([s.rate, s.streak, s.total]).toEqual([1, 5, 5]);
  });
  it('un jour manqué casse la série, pas le total ni la meilleure série', () => {
    const s = habitStats(daily, done('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-08'), '2027-01-09');
    expect([s.streak, s.bestStreak, s.total]).toEqual([1, 3, 4]);
    expect(s.rate).toBeCloseTo(4 / 5);
  });
  it('périodes incomplètes et jours off au prorata', () => {
    expect(habitSegments(perWeek('2027-01-07'), {}, '2027-01-10')[0]!.target).toBe(2);
    expect(habitSegments(perWeek('2027-01-04'), off('2027-01-06'), '2027-01-17')[0]!.target).toBe(3);
    expect(habitSegments(perWeek('2027-01-04'), off('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-07'), '2027-01-17')[0]!.target).toBe(1);
  });
  it('semaine entière off : neutre, la série continue', () => {
    const logs = { ...done('2027-01-04', '2027-01-05', '2027-01-06'), ...off('2027-01-11', '2027-01-12', '2027-01-13', '2027-01-14', '2027-01-15', '2027-01-16', '2027-01-17'), ...done('2027-01-18', '2027-01-19', '2027-01-20') };
    const s = habitStats(perWeek('2027-01-04'), logs, '2027-01-25');
    expect(s.segments[1]!.target).toBe(0);
    expect(s.streak).toBe(2);
  });
  it('changement de fréquence en cours de semaine', () => {
    const h: HabitRule = { startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency: { type: 'perWeek', count: 3 } }, { from: '2027-01-13', frequency: { type: 'daily' } }] };
    const segs = habitSegments(h, {}, '2027-01-17');
    const split = segs.find(s => s.start === '2027-01-11')!;
    expect([split.end, split.target]).toEqual(['2027-01-12', 1]);
    expect(segs.filter(s => s.start >= '2027-01-13')).toHaveLength(5);
  });
  it('quantité, jours précis, mensuel, archivage', () => {
    const q: HabitRule = { ...daily, target: { kind: 'quantity', amount: 8, unit: 'verres' } };
    expect(habitSegments(q, { '2027-01-04': { value: 6, status: 'done' } }, '2027-01-05')[0]!.done).toBe(0);
    const wd: HabitRule = { startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency: { type: 'weekdays', days: [1, 3, 5] } }] };
    expect(habitStats(wd, done('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-08'), '2027-01-09')).toMatchObject({ total: 4, rate: 1 });
    const pm: HabitRule = { startDate: '2027-02-15', target: { kind: 'check' }, schedule: [{ from: '2027-02-15', frequency: { type: 'perMonth', count: 10 } }] };
    expect(habitSegments(pm, {}, '2027-02-20')[0]!.target).toBe(5);
    expect(habitSegments({ ...daily, archivedDate: '2027-01-06' }, {}, '2027-01-20').at(-1)!.end).toBe('2027-01-06');
  });
});

describe('état de sauvegarde (§5.2)', () => {
  const run = (...evs: BackupEvent[]) => evs.reduce(backupReducer, initialBackupState());
  it('fichier généré ≠ sauvegarde confirmée', () => {
    const s = run({ type: 'change' }, { type: 'export-generated', verified: true, at: '2027-01-04T10:00:00.000Z' });
    expect(s.lastBackupConfirmedAt).toBeNull();
    expect(backupReminderDue(s, Date.parse('2027-01-04T11:00:00Z'))).toBe(true);
  });
  it('confirmation utilisateur seulement après un fichier généré', () => {
    expect(run({ type: 'user-confirmed-saved', at: '2027-01-04T10:00:00.000Z' }).lastBackupConfirmedAt).toBeNull();
    const s = run({ type: 'change' }, { type: 'export-generated', verified: true, at: 'x' }, { type: 'user-confirmed-saved', at: '2027-01-04T10:00:00.000Z' });
    expect([s.confirmedVia, s.changesSinceConfirmed]).toEqual(['user', 0]);
  });
  it('échecs de l\'auto-sauvegarde ne confirment rien', () => {
    const s = run({ type: 'auto-write', ok: true, at: '2027-01-04T10:00:00.000Z' }, { type: 'change' }, { type: 'auto-write', ok: false, error: 'permission-expired' });
    expect(s.auto.status).toBe('needs-permission');
    expect(s.lastBackupConfirmedAt).toBe('2027-01-04T10:00:00.000Z');
    expect(run({ type: 'auto-write', ok: false, error: 'write-interrupted' }).auto.status).toBe('error');
  });
  it('déclenchement opportuniste', () => {
    const enabled = backupReducer(initialBackupState(), { type: 'auto-configured', enabled: true, folderName: 'x', supported: true });
    const now = Date.parse('2027-01-05T10:00:00Z');
    expect(autoBackupDue(enabled, now, { trigger: 'launch' })).toBe(true);
    const fresh = backupReducer(enabled, { type: 'auto-write', ok: true, at: '2027-01-05T09:00:00.000Z' });
    expect(autoBackupDue(backupReducer(fresh, { type: 'change' }), now, { trigger: 'foreground' })).toBe(false);
    const many = backupReducer(fresh, { type: 'change', count: 50 });
    expect(autoBackupDue(many, now, { trigger: 'changes' })).toBe(true);
    expect(autoBackupDue(many, now, { trigger: 'changes', lastAttemptMs: now - 60_000 })).toBe(false);
    const unsupported = backupReducer(initialBackupState(), { type: 'auto-configured', enabled: false, folderName: null, supported: false });
    expect(autoBackupDue(unsupported, now, { trigger: 'launch' })).toBe(false);
  });
});
