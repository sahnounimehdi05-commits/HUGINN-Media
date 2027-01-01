import { Check, Minus, Plus } from 'lucide-react';
import { useData } from '../../app/data';
import type { HabitWithLogs } from '../../app/queries';
import { habitDay, type HabitDay } from '../../domain/daily';
import { cx } from '../../ui/cx';
import { iconFor, swatch } from '../../ui/icons';

const fmt = (n: number) => String(Math.round(n * 100) / 100).replace('.', ',');

export function dayLabel(d: HabitDay): string {
  switch (d.state) {
    case 'done': return 'Fait';
    case 'partial': return 'En cours';
    case 'off': return 'Journée au repos';
    case 'rest': return d.period ? 'Objectif de la période atteint' : 'Pas prévu aujourd\'hui';
    case 'inactive': return 'Inactive';
    default: return 'Pas encore';
  }
}

/** Ligne d'habitude cochable (oui/non) ou avec compteur (quantité). */
export function HabitCheck({ item, date, weekStartsOn, link }: { item: HabitWithLogs; date: string; weekStartsOn: 1 | 7; link?: (children: React.ReactNode) => React.ReactNode }) {
  const { repo } = useData();
  const { habit, rule, logs } = item;
  const day = habitDay(rule, logs, date, weekStartsOn);
  const Icon = iconFor(habit.icon);
  const title = String(habit.title);
  const target = rule.target;
  const done = day.state === 'done';
  const sub = [
    target.kind === 'quantity' ? `${fmt(day.value)} / ${fmt(target.amount)} ${target.unit}` : null,
    day.period ? `${day.period.done} / ${day.period.target} cette ${day.period.kind === 'week' ? 'semaine' : 'période'}` : null,
    day.state === 'off' || day.state === 'rest' ? dayLabel(day) : null,
  ].filter(Boolean).join(' · ');
  const setValue = (v: number) => repo.setHabitLog(habit.id, date, v <= 0 ? null : { value: v, status: 'done' });

  return (
    <div className={cx('flex min-h-16 items-center gap-3 py-2', (day.state === 'rest' || day.state === 'off') && 'opacity-75')}>
      <span aria-hidden className="grid size-10 shrink-0 place-items-center rounded-full" style={{ background: `color-mix(in srgb, ${swatch(habit.colorToken)} 28%, transparent)` }}>
        <Icon size={19} strokeWidth={1.6} className="text-ink" />
      </span>
      <div className="min-w-0 flex-1">
        {link ? link(<span className="block truncate text-ink">{title}</span>) : <span className="block truncate text-ink">{title}</span>}
        {sub && <span className="block text-sm text-ink-soft tabular">{sub}</span>}
      </div>
      {target.kind === 'check' ? (
        <button type="button" role="checkbox" aria-checked={done} aria-label={`${title} : ${done ? 'fait' : 'pas encore'}`}
          onClick={() => repo.toggleHabitLog(habit.id, date)}
          className={cx('grid size-11 shrink-0 cursor-pointer place-items-center rounded-full border-2 transition-colors duration-150',
            done ? 'border-sage bg-sage text-on-sage' : 'border-sage-mid text-transparent hover:bg-sage-soft')}>
          <Check size={20} strokeWidth={2.4} aria-hidden />
        </button>
      ) : (
        <div className="flex shrink-0 items-center gap-1" role="group" aria-label={`${title} : ${fmt(day.value)} ${target.unit}`}>
          <button type="button" aria-label={`Retirer 1 ${target.unit}`} disabled={day.value <= 0} onClick={() => setValue(day.value - 1)}
            className="grid size-11 cursor-pointer place-items-center rounded-full text-ink-soft hover:bg-sunken disabled:opacity-40"><Minus size={18} aria-hidden /></button>
          <button type="button" aria-label={`Ajouter 1 ${target.unit}`} onClick={() => setValue(day.value + 1)}
            className={cx('grid size-11 cursor-pointer place-items-center rounded-full border-2', done ? 'border-sage bg-sage text-on-sage' : 'border-sage-mid text-sage-deep hover:bg-sage-soft')}>
            {done ? <Check size={20} strokeWidth={2.4} aria-hidden /> : <Plus size={18} aria-hidden />}
          </button>
        </div>
      )}
    </div>
  );
}
