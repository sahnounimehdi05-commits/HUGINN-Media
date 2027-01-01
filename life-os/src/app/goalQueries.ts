import { useLiveQuery } from 'dexie-react-hooks';
import type { Row } from '../data/db';
import { goalProgress, type Dated, type GoalLike, type GoalProgress } from '../domain/goals';
import { useData } from './data';

export interface GoalView { goal: Row; milestones: Row[]; checkins: Row[]; progress: GoalProgress }

const dated = (r: Row): Dated => ({ date: r.date as string, value: r.value as number, createdAt: r.createdAt });

/** Tous les objectifs (hors corbeille) avec étapes, mesures et progression calculée. */
export function useGoals() {
  const { repo } = useData();
  return useLiveQuery(async () => {
    const [goals, milestones, checkins, weights] = await Promise.all([
      repo.listActive('goals'), repo.listActive('milestones'), repo.listActive('goalCheckins'), repo.listActive('measurements'),
    ]);
    const w = weights.filter(x => x.kind === 'weight').map(dated);
    return goals.map<GoalView>(goal => {
      const ms = milestones.filter(m => m.goalId === goal.id).sort((a, b) => (a.order as number) - (b.order as number));
      const cs = checkins.filter(c => c.goalId === goal.id).sort((a, b) => (a.date as string) < (b.date as string) ? 1 : -1);
      return { goal, milestones: ms, checkins: cs, progress: goalProgress(goal as unknown as GoalLike, { milestones: ms as never, checkins: cs.map(dated), weights: w }) };
    });
  }, [repo]);
}

export const HORIZON_LABEL: Record<string, string> = { short: 'Court terme', medium: 'Moyen terme', long: 'Long terme' };
export const STATUS_LABEL: Record<string, string> = { active: 'En cours', paused: 'En pause', achieved: 'Atteint', released: 'Libéré' };
