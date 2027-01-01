/**
 * Dates calendaires (LocalDate = "AAAA-MM-JJ") et date logique.
 * Arithmétique sur le calendrier, jamais en ajoutant 24 h de millisecondes (CONCEPTION.md §6.4).
 * Toutes les fonctions sont pures et indépendantes du fuseau du processus.
 */
export type LocalDate = string;
export type WallTime = string;

const pad = (n: number) => String(n).padStart(2, '0');
const DAY = 86_400_000;

const fromUTCms = (ms: number): LocalDate => {
  const d = new Date(ms);
  return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`;
};
const toUTCms = (ld: LocalDate): number => {
  const [y, m, d] = ld.split('-').map(Number) as [number, number, number];
  return Date.UTC(y, m - 1, d);
};

export const LOCAL_DATE_RE = /^\d{4}-\d{2}-\d{2}$/;
export const WALL_TIME_RE = /^([01]\d|2[0-3]):[0-5]\d$/;

/** Vrai si la chaîne est une date réelle du calendrier (refuse 2026-02-30). */
export function isValidLocalDate(s: string): boolean {
  if (!LOCAL_DATE_RE.test(s)) return false;
  const [y, m, d] = s.split('-').map(Number) as [number, number, number];
  if (y < 1900 || y > 2999) return false;
  return fromUTCms(Date.UTC(y, m - 1, d)) === s;
}

export const addDays = (ld: LocalDate, n: number): LocalDate => fromUTCms(toUTCms(ld) + n * DAY);
export const diffDays = (a: LocalDate, b: LocalDate): number => Math.round((toUTCms(b) - toUTCms(a)) / DAY);
/** 1 = lundi … 7 = dimanche. */
export const isoWeekday = (ld: LocalDate): number => ((new Date(toUTCms(ld)).getUTCDay() + 6) % 7) + 1;
export const weekStart = (ld: LocalDate, weekStartsOn: 1 | 7 = 1): LocalDate =>
  addDays(ld, -((isoWeekday(ld) - weekStartsOn + 7) % 7));
export const monthStart = (ld: LocalDate): LocalDate => ld.slice(0, 8) + '01';
export const daysInMonth = (ld: LocalDate): number => {
  const [y, m] = ld.split('-').map(Number) as [number, number];
  return new Date(Date.UTC(y, m, 0)).getUTCDate();
};
export const minDate = (a: LocalDate, b: LocalDate) => (a < b ? a : b);
export const maxDate = (a: LocalDate, b: LocalDate) => (a > b ? a : b);

/** Date logique à partir d'une heure murale : avant `dayStartHour`, on appartient encore à la veille (§6.1). */
export function logicalDate(wall: { date: LocalDate; time: WallTime }, dayStartHour = 0): LocalDate {
  return Number(wall.time.slice(0, 2)) < dayStartHour ? addDays(wall.date, -1) : wall.date;
}
