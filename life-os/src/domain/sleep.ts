/** Saisie du sommeil convertie en instants non ambigus (CONCEPTION.md §4.2, §6.4). */
import type { LocalDate, WallTime } from './dates';
import { resolveWallTime, wallOf } from './timezones';

export type AmbiguityChoice = 'earlier' | 'later';
export interface SleepInput {
  bed: { date: LocalDate; time: WallTime };
  wake: { date: LocalDate; time: WallTime };
  timeZone: string;
  bedChoice?: AmbiguityChoice;
  wakeChoice?: AmbiguityChoice;
}
export type SleepBuild =
  | { ok: true; record: { bedtimeAt: string; wakeAt: string; timeZone: string; date: LocalDate; durationMin: number } }
  | { ok: false; error: string; suggestion?: { date: LocalDate; time: WallTime } }
  | { ok: false; needsChoice: 'bed' | 'wake'; instants: [number, number] };

export const MAX_SLEEP_MIN = 20 * 60;

export function buildSleepLog(input: SleepInput): SleepBuild {
  const pick = (which: 'bed' | 'wake'): number | SleepBuild => {
    const w = input[which];
    const r = resolveWallTime(w.date, w.time, input.timeZone);
    const label = which === 'bed' ? 'heure de coucher' : 'heure de réveil';
    if (r.status === 'nonexistent') return { ok: false, error: `${label} inexistante ce jour-là`, suggestion: r.suggestion };
    if (r.status === 'ambiguous') {
      const choice = which === 'bed' ? input.bedChoice : input.wakeChoice;
      if (!choice) return { ok: false, needsChoice: which, instants: r.instants };
      return choice === 'later' ? r.instants[1] : r.instants[0];
    }
    return r.instants[0];
  };
  const b = pick('bed');
  if (typeof b !== 'number') return b;
  const w = pick('wake');
  if (typeof w !== 'number') return w;
  const durationMin = (w - b) / 60_000;
  if (durationMin <= 0) return { ok: false, error: 'le réveil doit être après le coucher' };
  if (durationMin > MAX_SLEEP_MIN) return { ok: false, error: 'durée supérieure à 20 h' };
  return {
    ok: true,
    record: {
      bedtimeAt: new Date(b).toISOString(), wakeAt: new Date(w).toISOString(), timeZone: input.timeZone,
      date: wallOf(w, input.timeZone).date, durationMin,
    },
  };
}
