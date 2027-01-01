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
