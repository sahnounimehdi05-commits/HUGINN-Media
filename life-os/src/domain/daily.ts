/**
 * Règles de l'écran « Aujourd'hui » (CONCEPTION.md §4.8, §6.2, §7.2) : état du jour d'une habitude,
 * progression en mots, plante, tâches du jour et « Reste d'hier ». Fonctions pures.
 */
import { addDays, type LocalDate } from './dates';
import { habitSegments, isAchieved, type HabitRule, type LogsByDate } from './habits';

export type HabitDayState =
  | 'done'        // réussi aujourd'hui
  | 'partial'     // quantité entamée mais sous la cible
  | 'off'         // jour « off » (neutre)
  | 'pending'     // attendu aujourd'hui, pas encore fait
  | 'rest'        // pas attendu aujourd'hui (jour non prévu, ou objectif de la période déjà atteint)
  | 'inactive';   // pas encore commencée, ou archivée

export interface HabitDay {
  state: HabitDayState;
  /** Compte sur la période en cours pour X/semaine ou X/mois. */
  period?: { done: number; target: number; kind: 'week' | 'month' };
  value: number;
}

export function activeVersion(h: HabitRule, date: LocalDate) {
  const sorted = [...h.schedule].sort((a, b) => (a.from < b.from ? -1 : 1));
  let v = sorted[0];
  for (const s of sorted) if (s.from <= date) v = s;
  return v!;
}

export function habitDay(h: HabitRule, logs: LogsByDate, date: LocalDate, weekStartsOn: 1 | 7 = 1): HabitDay {
  const log = logs[date];
  const value = log?.status === 'done' ? log.value : 0;
  if (date < h.startDate || (h.archivedDate && date > h.archivedDate)) return { state: 'inactive', value };
  if (log?.status === 'skipped') return { state: 'off', value };
  const done = isAchieved(h.target, log);
  const partial = !done && h.target.kind === 'quantity' && value > 0;
  const f = activeVersion(h, date).frequency;
  if (f.type === 'daily') return { state: done ? 'done' : partial ? 'partial' : 'pending', value };
  if (f.type === 'weekdays') {
    const iso = ((new Date(`${date}T00:00:00Z`).getUTCDay() + 6) % 7) + 1;
    if (done) return { state: 'done', value };
    if (!f.days.includes(iso)) return { state: 'rest', value };
    return { state: partial ? 'partial' : 'pending', value };
  }
  const seg = habitSegments(h, logs, date, weekStartsOn).find(s => s.start <= date && s.end >= date);
  const period = seg ? { done: seg.done, target: seg.target, kind: (f.type === 'perWeek' ? 'week' : 'month') as 'week' | 'month' } : undefined;
  if (done) return { state: 'done', value, period };
  if (period && period.done >= period.target) return { state: 'rest', value, period };
  return { state: partial ? 'partial' : 'pending', value, period };
}

/** « 4 habitudes sur 6 » : seules comptent celles attendues aujourd'hui (faites ou à faire). */
export function dayProgress(days: HabitDay[]) {
  const expected = days.filter(d => d.state === 'done' || d.state === 'pending' || d.state === 'partial');
  return { done: expected.filter(d => d.state === 'done').length, expected: expected.length };
}

/** Plante : 5 stades selon le total cumulé de jours réussis. Elle ne régresse jamais (le total ne diminue pas). */
export const PLANT_STAGES = [
  { min: 0, label: 'Graine' },
  { min: 1, label: 'Pousse' },
  { min: 10, label: 'Jeune plant' },
  { min: 30, label: 'Plante' },
  { min: 75, label: 'En fleurs' },
] as const;
export function plantStage(total: number): { index: number; label: string; next: number | null } {
  let index = 0;
  PLANT_STAGES.forEach((s, i) => { if (total >= s.min) index = i; });
  return { index, label: PLANT_STAGES[index]!.label, next: PLANT_STAGES[index + 1]?.min ?? null };
}

// ── Tâches

export interface TaskLike { id: string; status: 'todo' | 'done' | 'cancelled'; plannedDate: LocalDate | null; dueDate: LocalDate | null; priority: 'high' | 'normal' | 'low'; order: number; completedAt: string | null }

const PRIORITY = { high: 0, normal: 1, low: 2 } as const;
export const sortTasks = <T extends TaskLike>(ts: T[]) =>
  [...ts].sort((a, b) => (a.status === 'todo' ? 0 : 1) - (b.status === 'todo' ? 0 : 1) || PRIORITY[a.priority] - PRIORITY[b.priority] || a.order - b.order);

/**
 * - today : prévues aujourd'hui, ou sans date prévue mais dues aujourd'hui ; les tâches faites aujourd'hui restent visibles.
 * - leftover (« Reste d'hier ») : non faites et prévues un jour passé. Jamais déplacées en silence (§6.2).
 * - overdue : échéance dépassée (dueDate < aujourd'hui), quelle que soit la date prévue.
 */
export function taskBuckets<T extends TaskLike>(tasks: T[], today: LocalDate, completedToday: (t: T) => boolean) {
  const todayList = tasks.filter(t => t.status !== 'cancelled' && (
    t.plannedDate === today || (!t.plannedDate && t.dueDate === today) || (t.status === 'done' && completedToday(t) && (t.plannedDate ?? t.dueDate ?? today) <= today)
  ) && !(t.status === 'todo' && t.plannedDate && t.plannedDate < today));
  const leftover = tasks.filter(t => t.status === 'todo' && !!t.plannedDate && t.plannedDate < today);
  const overdue = new Set(tasks.filter(t => t.status === 'todo' && !!t.dueDate && t.dueDate < today).map(t => t.id));
  return { today: sortTasks(todayList), leftover: sortTasks(leftover), overdue };
}

/** Report en un geste. */
export const postponeTo = (today: LocalDate, when: 'today' | 'tomorrow' | 'next-week') =>
  when === 'today' ? today : when === 'tomorrow' ? addDays(today, 1) : addDays(today, 7);
