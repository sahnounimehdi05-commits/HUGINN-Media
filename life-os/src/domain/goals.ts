import { addDays, diffDays, type LocalDate } from './dates';
/** Progression d'un objectif mesurable (CONCEPTION.md §4.4). */
export type MetricState = 'no-data' | 'behind-start' | 'in-progress' | 'reached' | 'beyond';
export interface MetricProgress { raw: number | null; display: number | null; state: MetricState }

export function metricProgress(metric: { baseline: number; target: number }, current: number | null): MetricProgress {
  const { baseline, target } = metric;
  if (!Number.isFinite(baseline) || !Number.isFinite(target)) throw new Error('valeurs invalides');
  if (baseline === target) throw new Error('baseline = target interdit');
  if (current == null) return { raw: null, display: null, state: 'no-data' };
  const raw = (current - baseline) / (target - baseline);
  const state: MetricState = raw > 1 ? 'beyond' : raw === 1 ? 'reached' : raw < 0 ? 'behind-start' : 'in-progress';
  return { raw, display: Math.min(1, Math.max(0, raw)), state };
}

// ── Étape 3 : progression complète, textes, examens, échéances ─────────────────


export interface Dated { date: LocalDate; value: number; createdAt: string }
/** Dernière mesure par date ; à date égale, la plus récente en createdAt (§4.4). */
export function latestValue(rows: Dated[]): number | null {
  let best: Dated | null = null;
  for (const r of rows) if (!best || r.date > best.date || (r.date === best.date && r.createdAt > best.createdAt)) best = r;
  return best ? best.value : null;
}

export interface GoalLike {
  progressMode: 'milestones' | 'metric' | 'manual';
  startDate: LocalDate;
  metric: { unit: string; baseline: number; target: number; source: 'checkins' | 'weight'; decimals: number } | null;
}
export interface GoalProgress { ratio: number | null; text: string; reached: boolean }

const num = (n: number, decimals: number) => n.toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: decimals });

/** Texte de progression d'un indicateur, dans les deux sens, sans jamais afficher de valeur négative. */
export function metricText(m: NonNullable<GoalLike['metric']>, current: number | null): string {
  if (current === null) return 'Pas encore de mesure';
  const p = metricProgress(m, current);
  const d = m.decimals;
  const up = m.target > m.baseline;
  if (p.state === 'behind-start') return `${num(Math.abs(current - m.baseline), d)} ${m.unit} ${up ? 'en dessous' : 'au-dessus'} du point de départ`;
  if (p.state === 'beyond') return `Cible dépassée de ${num(Math.abs(current - m.target), d)} ${m.unit}`;
  if (up) return `${num(current, d)} / ${num(m.target, d)} ${m.unit}`;
  return `${num(m.baseline - current, d)} ${m.unit} de chemin fait sur ${num(m.baseline - m.target, d)}`;
}

export function goalProgress(g: GoalLike, data: { milestones: { doneAt: string | null }[]; checkins: Dated[]; weights: Dated[] }): GoalProgress {
  if (g.progressMode === 'milestones') {
    const total = data.milestones.length;
    if (!total) return { ratio: null, text: 'Aucune étape pour l\'instant', reached: false };
    const done = data.milestones.filter(m => m.doneAt).length;
    return { ratio: done / total, text: `${done} étape${done > 1 ? 's' : ''} sur ${total}`, reached: done === total };
  }
  if (g.progressMode === 'manual') {
    const v = latestValue(data.checkins);
    if (v === null) return { ratio: null, text: 'Pas encore d\'estimation', reached: false };
    const r = Math.min(100, Math.max(0, v)) / 100;
    return { ratio: r, text: `${Math.round(r * 100)} % (estimation)`, reached: r >= 1 };
  }
  const m = g.metric!;
  const rows = m.source === 'weight' ? data.weights.filter(w => w.date >= g.startDate) : data.checkins;
  const current = latestValue(rows);
  const p = metricProgress(m, current);
  return { ratio: p.display, text: metricText(m, current), reached: p.raw !== null && p.raw >= 1 };
}

// Étapes d'examen (§7.3) : statut DÉRIVÉ, jamais saisi.
export type ExamStatus = 'validated' | 'planned' | 'retake' | 'todo';
export interface AttemptLike { outcome: 'planned' | 'passed' | 'failed' | 'absent'; date: LocalDate | null }
export function examStatus(m: { doneAt: string | null; attempts: AttemptLike[] }): ExamStatus {
  if (m.doneAt) return 'validated';
  const last = m.attempts.at(-1);
  if (last?.outcome === 'planned') return 'planned';
  if (last?.outcome === 'failed' || last?.outcome === 'absent') return 'retake';
  return 'todo';
}
export const EXAM_STATUS_LABEL: Record<ExamStatus, string> = { validated: 'Validée', planned: 'Épreuve prévue', retake: 'À repasser', todo: 'À préparer' };

/** Échéances : étapes non faites des objectifs actifs, dues d'ici `days` jours (en retard comprises). */
export function upcomingDeadlines<M extends { goalId: string; dueDate: LocalDate | null; doneAt: string | null }>(
  milestones: M[], activeGoalIds: Set<string>, today: LocalDate, days = 30,
): (M & { inDays: number })[] {
  const limit = addDays(today, days);
  return milestones
    .filter(m => !m.doneAt && m.dueDate && m.dueDate <= limit && activeGoalIds.has(m.goalId))
    .map(m => ({ ...m, inDays: diffDays(today, m.dueDate!) }))
    .sort((a, b) => a.inDays - b.inDays);
}
export function inDaysText(n: number): string {
  if (n === 0) return 'aujourd\'hui';
  if (n === 1) return 'demain';
  if (n === -1) return 'hier';
  return n > 0 ? `dans ${n} jours` : `il y a ${-n} jours`;
}
