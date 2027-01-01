/**
 * Heure murale ↔ instant, dans un fuseau IANA explicite (CONCEPTION.md §6.4).
 * Fondé sur Intl uniquement : aucun résultat ne dépend du fuseau du processus.
 */
import type { LocalDate, WallTime } from './dates';

const pad = (n: number) => String(n).padStart(2, '0');
const DAY = 86_400_000;
const formatters = new Map<string, Intl.DateTimeFormat>();

function formatter(tz: string): Intl.DateTimeFormat {
  let f = formatters.get(tz);
  if (!f) {
    f = new Intl.DateTimeFormat('en-US', {
      timeZone: tz, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit',
      hour: '2-digit', minute: '2-digit', second: '2-digit',
    });
    formatters.set(tz, f);
  }
  return f;
}

export function isValidTimeZone(tz: string): boolean {
  try { formatter(tz); return true; } catch { return false; }
}

/** Fuseau de l'appareil. */
export const deviceTimeZone = (): string => Intl.DateTimeFormat().resolvedOptions().timeZone;

/** Décalage (minutes) du fuseau à l'instant t : heure locale − UTC. */
export function offsetAt(tz: string, t: number): number {
  const p: Record<string, string> = {};
  for (const x of formatter(tz).formatToParts(t)) p[x.type] = x.value;
  const asUTC = Date.UTC(+p.year!, +p.month! - 1, +p.day!, +p.hour!, +p.minute!, +p.second!);
  return Math.round((asUTC - Math.floor(t / 1000) * 1000) / 60_000);
}

/** Heure murale (date + HH:mm) d'un instant dans un fuseau. */
export function wallOf(t: number, tz: string): { date: LocalDate; time: WallTime } {
  const d = new Date(t + offsetAt(tz, t) * 60_000);
  return {
    date: `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`,
    time: `${pad(d.getUTCHours())}:${pad(d.getUTCMinutes())}`,
  };
}

export type WallResolution =
  | { status: 'ok'; instants: [number] }
  | { status: 'ambiguous'; instants: [number, number] }
  | { status: 'nonexistent'; instants: []; suggestion: { date: LocalDate; time: WallTime } };

/** Convertit date + heure murale + fuseau en instant(s) : un, deux (heure d'hiver) ou aucun (heure d'été). */
export function resolveWallTime(date: LocalDate, time: WallTime, tz: string): WallResolution {
  const [y, m, d] = date.split('-').map(Number) as [number, number, number];
  const [hh, mm] = time.split(':').map(Number) as [number, number];
  const wall = Date.UTC(y, m - 1, d, hh, mm);
  const offsets = new Set([-1, 0, 1].map(k => offsetAt(tz, wall + k * DAY)));
  const instants = [...new Set([...offsets].map(o => wall - o * 60_000))]
    .filter(t => offsetAt(tz, t) === (wall - t) / 60_000)
    .sort((a, b) => a - b);
  if (instants.length === 2) return { status: 'ambiguous', instants: [instants[0]!, instants[1]!] };
  if (instants.length === 1) return { status: 'ok', instants: [instants[0]!] };
  const before = offsetAt(tz, wall - DAY);
  return { status: 'nonexistent', instants: [], suggestion: wallOf(wall - before * 60_000, tz) };
}
