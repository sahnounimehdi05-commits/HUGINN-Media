import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router';
import { useData } from '../../app/data';
import { useSettings } from '../../app/hooks';
import { useHabits } from '../../app/queries';
import { useToday } from '../../app/today';
import { addDays, weekStart } from '../../domain/dates';
import { habitDay, plantStage, PLANT_STAGES } from '../../domain/daily';
import { describeFrequency, habitStats, type Frequency } from '../../domain/habits';
import { Button } from '../../ui/Button';
import { ConfirmDialog } from '../../ui/ConfirmDialog';
import { cx } from '../../ui/cx';
import { Meta, PageHeader, Section } from '../../ui/Layout';
import { Plant } from '../../ui/Plant';
import { formatLongDate } from '../../ui/format';
import { dayLabel } from './HabitCheck';
import { HabitForm } from './HabitForm';
import { pct } from './HabitsPage';

const WEEKS = 12;

/** Détail d'une habitude : indicateurs, plante, grille d'historique modifiable, fréquences successives. */
export function HabitDetail() {
  const { id } = useParams();
  const settings = useSettings();
  const today = useToday();
  const { repo } = useData();
  const navigate = useNavigate();
  const items = useHabits(settings?.dayStartHour ?? 0);
  const goal = useLiveQuery(async () => {
    const h = id ? await repo.get('habits', id) : undefined;
    return h?.goalId ? repo.get('goals', h.goalId as string) : null;
  }, [repo, id]);
  const [editing, setEditing] = useState(false);
  const [deleting, setDeleting] = useState(false);
  if (!settings || !items) return null;
  const item = items.find(i => i.habit.id === id);
  if (!item) return <><PageHeader title="Habitude introuvable" /><Link className="text-sage-deep underline underline-offset-4" to="/habitudes">Retour aux habitudes</Link></>;
  const { habit, rule, logs } = item;
  const ws = settings.weekStartsOn;
  const st = habitStats(rule, logs, today.date, ws);
  const plant = plantStage(st.total);
  const schedule = habit.schedule as { from: string; frequency: Frequency }[];
  const isQty = rule.target.kind === 'quantity';

  const gridStart = weekStart(addDays(today.date, -7 * (WEEKS - 1)), ws);
  const weeks: string[][] = [];
  for (let w = 0; w < WEEKS; w++) weeks.push(Array.from({ length: 7 }, (_, d) => addDays(gridStart, w * 7 + d)));
  const cycle = async (date: string) => {
    const log = logs[date];
    const full = rule.target.kind === 'quantity' ? rule.target.amount : 1;
    if (!log) await repo.setHabitLog(habit.id, date, { value: full, status: 'done' });
    else if (log.status === 'done') await repo.setHabitLog(habit.id, date, { value: 0, status: 'skipped' });
    else await repo.setHabitLog(habit.id, date, null);
  };

  return (
    <>
      <PageHeader eyebrow="Habitude" title={String(habit.title)}>
        {habit.archivedAt ? 'Archivée — son historique est conservé.' : describeFrequency(schedule.at(-1)!.frequency)}
        {goal && <> · liée à l'objectif <Link className="text-sage-deep underline underline-offset-4" to={`/objectifs/${goal.id}`}>{String(goal.title)}</Link></>}
      </PageHeader>
      <div className="mb-8 flex flex-wrap gap-3">
        <Button onClick={() => setEditing(true)}>Modifier</Button>
        {!habit.archivedAt && habitDay(rule, logs, today.date, ws).state !== 'inactive' && (
          <Button variant="quiet" onClick={() => repo.setHabitLog(habit.id, today.date, logs[today.date]?.status === 'skipped' ? null : { value: 0, status: 'skipped' })}>
            {logs[today.date]?.status === 'skipped' ? 'Annuler le repos d\'aujourd\'hui' : 'Journée au repos aujourd\'hui'}
          </Button>
        )}
        <Button variant="quiet" onClick={() => repo.update('habits', habit.id, { archivedAt: habit.archivedAt ? null : new Date().toISOString() })}>{habit.archivedAt ? 'Réactiver' : 'Archiver'}</Button>
        <Button variant="quiet" onClick={() => setDeleting(true)}>Supprimer</Button>
      </div>

      <section className="grid gap-6 border-t border-line pt-8 pb-10 sm:grid-cols-[auto_1fr] sm:items-center">
        <div className="flex items-center gap-4">
          <Plant stage={plant.index} size={72} />
          <div>
            <p className="font-serif text-[22px]">{plant.label}</p>
            <p className="text-sm text-ink-soft">{plant.next ? `Prochain stade à ${plant.next} jours réussis` : `Dernier stade (${PLANT_STAGES.length}/${PLANT_STAGES.length})`}</p>
          </div>
        </div>
        <dl className="sm:pl-6">
          <Meta label="Régularité sur 30 jours">{pct(st.rate)}</Meta>
          <Meta label="Total de jours réussis">{st.total}</Meta>
          <Meta label="Série en cours">{st.streak} {schedule.at(-1)!.frequency.type === 'perWeek' ? 'semaine(s)' : schedule.at(-1)!.frequency.type === 'perMonth' ? 'mois' : 'jour(s)'}</Meta>
          <Meta label="Meilleure série">{st.bestStreak}</Meta>
        </dl>
      </section>

      <Section id="historique" title="Historique" description={`Touche un jour pour le modifier : fait${isQty ? ' (quantité complète)' : ''} → journée au repos → vide.`}>
        <div className="overflow-x-auto">
          <table className="border-separate border-spacing-1" aria-label="Historique des 12 dernières semaines">
            <thead><tr>{['L', 'M', 'M', 'J', 'V', 'S', 'D'].map((d, i) => <th key={i} scope="col" className="text-xs font-normal text-ink-soft">{ws === 7 ? ['D', 'L', 'M', 'M', 'J', 'V', 'S'][i] : d}</th>)}</tr></thead>
            <tbody>
              {weeks.map(w => (
                <tr key={w[0]}>
                  {w.map(date => {
                    const d = habitDay(rule, logs, date, ws);
                    const future = date > today.date;
                    const disabled = future || d.state === 'inactive';
                    return (
                      <td key={date}>
                        <button type="button" disabled={disabled} onClick={() => cycle(date)}
                          aria-label={`${formatLongDate(date)} : ${future ? 'à venir' : dayLabel(d)}`}
                          className={cx('block size-8 cursor-pointer rounded-sm border disabled:cursor-default',
                            d.state === 'done' && 'border-sage bg-sage',
                            d.state === 'partial' && 'border-sage bg-sage-soft',
                            d.state === 'off' && 'border-line bg-[repeating-linear-gradient(135deg,var(--lo-sunken)_0_3px,transparent_3px_6px)]',
                            (d.state === 'pending' || d.state === 'rest') && !future && 'border-line bg-surface',
                            (future || d.state === 'inactive') && 'border-transparent bg-sunken/50',
                            date === today.date && 'outline-2 outline-offset-1 outline-ink-soft')} />
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="mt-3 flex flex-wrap gap-4 text-sm text-ink-soft">
          <span className="inline-flex items-center gap-1.5"><span className="size-3 rounded-[3px] bg-sage" />fait</span>
          {isQty && <span className="inline-flex items-center gap-1.5"><span className="size-3 rounded-[3px] border border-sage bg-sage-soft" />en cours</span>}
          <span className="inline-flex items-center gap-1.5"><span className="size-3 rounded-[3px] border border-line bg-[repeating-linear-gradient(135deg,var(--lo-sunken)_0_2px,transparent_2px_4px)]" />repos</span>
        </p>
      </Section>

      <Section id="frequences" title="Fréquences successives">
        <ul className="space-y-2">
          {[...schedule].reverse().map(v => <li key={v.from} className="flex flex-wrap justify-between gap-2"><span>{describeFrequency(v.frequency)}</span><span className="text-ink-soft">depuis le {formatLongDate(v.from)}</span></li>)}
        </ul>
      </Section>

      {editing && <HabitForm open onOpenChange={setEditing} habit={habit} />}
      <ConfirmDialog open={deleting} onOpenChange={setDeleting} title="Mettre cette habitude à la corbeille ?"
        description="Elle part à la corbeille avec tout son historique, d'où tu peux la restaurer. Pour la garder sans la voir chaque jour, archive-la plutôt."
        confirmLabel="Mettre à la corbeille" onConfirm={async () => { await repo.softDelete('habits', habit.id); navigate('/habitudes'); }} />
    </>
  );
}
