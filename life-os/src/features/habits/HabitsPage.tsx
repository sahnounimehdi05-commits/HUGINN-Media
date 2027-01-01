import { ArrowDown, ArrowUp } from 'lucide-react';
import { useState } from 'react';
import { Link } from 'react-router';
import { useData } from '../../app/data';
import { useSettings } from '../../app/hooks';
import { useHabits } from '../../app/queries';
import { useToday } from '../../app/today';
import { plantStage } from '../../domain/daily';
import { describeFrequency, habitStats } from '../../domain/habits';
import { Button } from '../../ui/Button';
import { PageHeader } from '../../ui/Layout';
import { Plant } from '../../ui/Plant';
import { HabitCheck } from './HabitCheck';
import { HabitForm } from './HabitForm';

export const pct = (r: number | null) => (r === null ? 'pas encore de données' : `${Math.round(r * 100)} %`);

export function HabitsPage() {
  const settings = useSettings();
  const today = useToday();
  const { repo } = useData();
  const items = useHabits(settings?.dayStartHour ?? 0);
  const [creating, setCreating] = useState(false);
  if (!settings || !items) return null;
  const ws = settings.weekStartsOn;
  const active = items.filter(i => !i.habit.archivedAt);
  const archived = items.filter(i => i.habit.archivedAt);
  const move = (idx: number, dir: -1 | 1) => {
    const ids = active.map(i => i.habit.id);
    const [x] = ids.splice(idx, 1);
    ids.splice(idx + dir, 0, x!);
    void repo.reorder('habits', ids);
  };

  return (
    <>
      <PageHeader title="Habitudes">
        La régularité compte plus que la perfection : un jour manqué ne fait pas disparaître ce que tu as construit.
      </PageHeader>
      <div className="mb-8"><Button variant="primary" onClick={() => setCreating(true)}>Nouvelle habitude</Button></div>
      {active.length === 0 ? (
        <p className="rounded-lg border border-dashed border-line px-6 py-10 text-center text-ink-soft">Aucune habitude pour l'instant. Commence petit : une seule suffit.</p>
      ) : (
        <ul className="divide-y divide-line border-y border-line" aria-label="Tes habitudes">
          {active.map((item, idx) => {
            const st = habitStats(item.rule, item.logs, today.date, ws);
            const plant = plantStage(st.total);
            const freq = (item.habit.schedule as { frequency: Parameters<typeof describeFrequency>[0] }[]).at(-1)!.frequency;
            return (
              <li key={item.habit.id} className="py-2">
                <HabitCheck item={item} date={today.date} weekStartsOn={ws}
                  link={c => <Link to={`/habitudes/${item.habit.id}`} className="hover:underline underline-offset-4">{c}</Link>} />
                <div className="flex flex-wrap items-center gap-x-5 gap-y-1 pb-2 pl-[52px] text-sm text-ink-soft">
                  <span>{describeFrequency(freq)}</span>
                  <span>Régularité 30 j : <span className="text-ink tabular">{pct(st.rate)}</span></span>
                  <span>Total : <span className="text-ink tabular">{st.total}</span></span>
                  <span className="inline-flex items-center gap-1"><Plant stage={plant.index} size={22} />{plant.label}</span>
                  <span className="ml-auto flex">
                    <button type="button" aria-label={`Monter ${String(item.habit.title)}`} disabled={idx === 0} onClick={() => move(idx, -1)} className="grid size-11 cursor-pointer place-items-center rounded-full hover:bg-sunken disabled:opacity-30"><ArrowUp size={16} aria-hidden /></button>
                    <button type="button" aria-label={`Descendre ${String(item.habit.title)}`} disabled={idx === active.length - 1} onClick={() => move(idx, 1)} className="grid size-11 cursor-pointer place-items-center rounded-full hover:bg-sunken disabled:opacity-30"><ArrowDown size={16} aria-hidden /></button>
                  </span>
                </div>
              </li>
            );
          })}
        </ul>
      )}
      {archived.length > 0 && (
        <section className="mt-10">
          <h2 className="text-[20px]">Archivées</h2>
          <ul className="mt-3 divide-y divide-line border-y border-line">
            {archived.map(i => <li key={i.habit.id} className="py-3"><Link className="text-ink-soft hover:underline underline-offset-4" to={`/habitudes/${i.habit.id}`}>{String(i.habit.title)}</Link></li>)}
          </ul>
        </section>
      )}
      {creating && <HabitForm open onOpenChange={setCreating} />}
    </>
  );
}
