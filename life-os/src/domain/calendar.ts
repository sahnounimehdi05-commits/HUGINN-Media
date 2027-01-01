/**
 * Calendrier (CONCEPTION.md §6.2, §6.4) : les événements sont des repères d'agenda en date civile + heure murale.
 * Pour classer « À venir », on calcule un instant : heure ambiguë → première occurrence ; inexistante → décalée du saut.
 */
import { addDays, daysInMonth, monthStart, weekStart, type LocalDate, type WallTime } from './dates';
import { resolveWallTime } from './timezones';

export interface EventLike { date: LocalDate; allDay: boolean; start: WallTime | null; end: WallTime | null; endDate: LocalDate | null; timeZone: string }

export function wallToInstant(date: LocalDate, time: WallTime, tz: string): number {
  const r = resolveWallTime(date, time, tz);
  if (r.status === 'nonexistent') return resolveWallTime(r.suggestion.date, r.suggestion.time, tz).instants[0]!;
  return r.instants[0];
}
export const eventStart = (e: EventLike) => wallToInstant(e.date, e.allDay ? '00:00' : e.start!, e.timeZone);
export function eventEnd(e: EventLike): number {
  const lastDay = e.endDate ?? e.date;
  if (e.allDay) return wallToInstant(addDays(lastDay, 1), '00:00', e.timeZone);
  if (e.end) return wallToInstant(lastDay, e.end, e.timeZone);
  return eventStart(e) + 3_600_000; // sans heure de fin : occupe 1 h pour le classement
}
/** Avertissement pour une heure inexistante ce jour-là (acceptée telle quelle, §6.4). */
export function wallTimeWarning(date: LocalDate, time: WallTime | null, tz: string): string | null {
  if (!time) return null;
  const r = resolveWallTime(date, time, tz);
  return r.status === 'nonexistent' ? `${time} n'existe pas ce jour-là (changement d'heure). L'événement est gardé à cette heure ; pour l'ordre, il compte comme ${r.suggestion.time}.` : null;
}

export const occursOn = (e: EventLike, d: LocalDate) => e.date <= d && d <= (e.endDate ?? e.date);

/** Les N prochains événements non terminés, par instant réel (§6.2). */
export function upcoming<E extends EventLike>(events: E[], nowMs: number, n = 5): E[] {
  return events.filter(e => eventEnd(e) > nowMs).sort((a, b) => eventStart(a) - eventStart(b)).slice(0, n);
}

/** Tri pour un jour : toute la journée d'abord, puis par heure murale. */
export const sortForDay = <E extends EventLike>(es: E[]) =>
  [...es].sort((a, b) => Number(b.allDay) - Number(a.allDay) || (a.start ?? '').localeCompare(b.start ?? ''));

export const weekDates = (d: LocalDate, ws: 1 | 7) => Array.from({ length: 7 }, (_, i) => addDays(weekStart(d, ws), i));

/** Grille du mois : semaines complètes couvrant le mois de `d`. */
export function monthGrid(d: LocalDate, ws: 1 | 7): LocalDate[][] {
  const first = monthStart(d);
  const last = addDays(first, daysInMonth(first) - 1);
  const weeks: LocalDate[][] = [];
  for (let w = weekStart(first, ws); w <= last; w = addDays(w, 7)) weeks.push(Array.from({ length: 7 }, (_, i) => addDays(w, i)));
  return weeks;
}

export const addMonths = (d: LocalDate, n: number): LocalDate => {
  const [y, m] = d.split('-').map(Number) as [number, number];
  const t = new Date(Date.UTC(y, m - 1 + n, 1));
  return `${t.getUTCFullYear()}-${String(t.getUTCMonth() + 1).padStart(2, '0')}-01`;
};

/** Fin d'un créneau de tâche (HH:mm, peut dépasser minuit → « +1 j »). */
export function blockEnd(start: WallTime, durationMin: number): { time: WallTime; nextDay: boolean } {
  const [h, m] = start.split(':').map(Number) as [number, number];
  const t = h * 60 + m + durationMin;
  return { time: `${String(Math.floor(t / 60) % 24).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`, nextDay: t >= 1440 };
}
