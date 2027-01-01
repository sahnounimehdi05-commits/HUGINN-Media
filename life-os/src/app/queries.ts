/** Requêtes réactives partagées par plusieurs écrans. */
import { useLiveQuery } from 'dexie-react-hooks';
import type { Row } from '../data/db';
import type { HabitRule, LogsByDate } from '../domain/habits';
import { logicalDate } from '../domain/dates';
import { deviceTimeZone, wallOf } from '../domain/timezones';
import { useData } from './data';

const byOrder = (a: Row, b: Row) => (a.order as number) - (b.order as number);

export function useAreas() {
  const { repo } = useData();
  return useLiveQuery(async () => (await repo.listActive('areas')).sort(byOrder), [repo]);
}

export interface HabitWithLogs { habit: Row; rule: HabitRule; logs: LogsByDate }

/** Date logique d'un instant sur cet appareil (ex. archivage, tâche faite). */
export const logicalDateOf = (iso: string, dayStartHour: number) => logicalDate(wallOf(Date.parse(iso), deviceTimeZone()), dayStartHour);

export function toRule(h: Row, dayStartHour: number): HabitRule {
  return {
    startDate: h.startDate as string,
    archivedDate: h.archivedAt ? logicalDateOf(h.archivedAt as string, dayStartHour) : null,
    target: h.target as HabitRule['target'],
    schedule: h.schedule as HabitRule['schedule'],
  };
}

/** Habitudes actives (hors corbeille), archivées comprises, avec leurs réalisations indexées par date. */
export function useHabits(dayStartHour: number) {
  const { repo, db } = useData();
  return useLiveQuery(async () => {
    const habits = (await repo.listActive('habits')).sort(byOrder);
    const logs = (await db.rows('habitLogs').toArray()).filter(l => !l.deletedAt);
    const byHabit = new Map<string, LogsByDate>();
    for (const l of logs) {
      const m = byHabit.get(l.habitId as string) ?? {};
      m[l.date as string] = { value: l.value as number, status: l.status as 'done' | 'skipped' };
      byHabit.set(l.habitId as string, m);
    }
    return habits.map<HabitWithLogs>(h => ({ habit: h, rule: toRule(h, dayStartHour), logs: byHabit.get(h.id) ?? {} }));
  }, [repo, db, dayStartHour]);
}

export function useTasks() {
  const { repo } = useData();
  return useLiveQuery(() => repo.listActive('tasks'), [repo]);
}
