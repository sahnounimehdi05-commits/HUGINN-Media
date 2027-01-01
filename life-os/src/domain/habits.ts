/** Fréquences d'habitudes : segments, cibles au prorata, régularité, série (CONCEPTION.md §4.8). */
import { addDays, daysInMonth, isoWeekday, maxDate, minDate, monthStart, weekStart, type LocalDate } from './dates';

export type Frequency =
  | { type: 'daily' }
  | { type: 'weekdays'; days: number[] }
  | { type: 'perWeek'; count: number }
  | { type: 'perMonth'; count: number };
export interface ScheduleVersion { from: LocalDate; frequency: Frequency }
export type HabitTarget = { kind: 'check' } | { kind: 'quantity'; amount: number; unit: string };
export interface HabitRule { startDate: LocalDate; archivedDate?: LocalDate | null; target: HabitTarget; schedule: ScheduleVersion[] }
export interface DayLog { value: number; status: 'done' | 'skipped' }
export type LogsByDate = Record<LocalDate, DayLog | undefined>;
export interface Segment { start: LocalDate; end: LocalDate; target: number; done: number; closed: boolean }

const FAR_FUTURE = '9999-12-31';
const roundHalfUp = (x: number) => Math.floor(x + 0.5);

export const isAchieved = (target: HabitTarget, log: DayLog | undefined): boolean =>
  !!log && log.status === 'done' && (target.kind === 'check' || log.value >= target.amount);

export function habitSegments(h: HabitRule, logs: LogsByDate, today: LocalDate, weekStartsOn: 1 | 7 = 1): Segment[] {
  const versions = [...h.schedule].sort((a, b) => (a.from < b.from ? -1 : 1));
  const segs: Segment[] = [];
  versions.forEach((v, i) => {
    const vStart = maxDate(v.from, h.startDate);
    let vEnd = i + 1 < versions.length ? addDays(versions[i + 1]!.from, -1) : FAR_FUTURE;
    if (h.archivedDate) vEnd = minDate(vEnd, h.archivedDate);
    if (vStart > vEnd) return;
    const f = v.frequency;
    if (f.type === 'daily' || f.type === 'weekdays') {
      for (let d = vStart; d <= minDate(vEnd, today); d = addDays(d, 1)) {
        if (f.type === 'weekdays' && !f.days.includes(isoWeekday(d))) continue;
        segs.push({ start: d, end: d, target: logs[d]?.status === 'skipped' ? 0 : 1, done: isAchieved(h.target, logs[d]) ? 1 : 0, closed: d < today });
      }
      return;
    }
    for (let p = f.type === 'perWeek' ? weekStart(vStart, weekStartsOn) : monthStart(vStart); p <= minDate(vEnd, today);) {
      const periodDays = f.type === 'perWeek' ? 7 : daysInMonth(p);
      const pEnd = addDays(p, periodDays - 1);
      const start = maxDate(p, vStart);
      const end = minDate(pEnd, vEnd);
      let available = 0;
      let done = 0;
      for (let d = start; d <= end; d = addDays(d, 1)) {
        if (logs[d]?.status !== 'skipped') available++;
        if (d <= today && isAchieved(h.target, logs[d])) done++;
      }
      segs.push({ start, end, target: Math.min(available, roundHalfUp((f.count * available) / periodDays)), done, closed: end < today });
      p = addDays(pEnd, 1);
    }
  });
  return segs;
}

export interface HabitStats { segments: Segment[]; rate: number | null; streak: number; bestStreak: number; total: number }

export function habitStats(h: HabitRule, logs: LogsByDate, today: LocalDate, weekStartsOn: 1 | 7 = 1, windowDays = 30): HabitStats {
  const segments = habitSegments(h, logs, today, weekStartsOn);
  const counted = (s: Segment) => s.target > 0 && (s.closed || s.done >= s.target);
  const windowStart = addDays(today, -(windowDays - 1));
  const inWin = segments.filter(s => counted(s) && s.end >= windowStart);
  const tgt = inWin.reduce((a, s) => a + s.target, 0);
  const rate = tgt === 0 ? null : inWin.reduce((a, s) => a + Math.min(s.done, s.target), 0) / tgt;
  let streak = 0;
  for (const s of [...segments].reverse()) {
    if (s.target === 0 || (!s.closed && s.done < s.target)) continue;
    if (s.done >= s.target) streak++;
    else break;
  }
  let bestStreak = 0;
  let run = 0;
  for (const s of segments) {
    if (s.target === 0 || (!s.closed && s.done < s.target)) continue;
    run = s.done >= s.target ? run + 1 : 0;
    bestStreak = Math.max(bestStreak, run);
  }
  const total = Object.entries(logs).filter(([d, l]) => d >= h.startDate && d <= today && isAchieved(h.target, l)).length;
  return { segments, rate, streak, bestStreak, total };
}

/**
 * Nouvelle fréquence à partir de `from` (§4.8) : les versions antérieures sont gardées telles quelles,
 * celles qui commençaient à `from` ou après sont remplacées.
 */
export function withScheduleChange(schedule: ScheduleVersion[], from: LocalDate, frequency: Frequency): ScheduleVersion[] {
  const kept = [...schedule].sort((a, b) => (a.from < b.from ? -1 : 1)).filter(v => v.from < from);
  const last = kept.at(-1);
  if (last && JSON.stringify(last.frequency) === JSON.stringify(frequency)) return kept;
  return [...kept, { from, frequency }];
}

export function describeFrequency(f: Frequency): string {
  const DAYS = ['lun', 'mar', 'mer', 'jeu', 'ven', 'sam', 'dim'];
  switch (f.type) {
    case 'daily': return 'Tous les jours';
    case 'weekdays': return [...f.days].sort().map(d => DAYS[d - 1]).join(', ');
    case 'perWeek': return `${f.count} fois par semaine`;
    case 'perMonth': return `${f.count} fois par mois`;
  }
}
