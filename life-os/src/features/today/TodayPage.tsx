import { useState, type FormEvent, type ReactNode } from 'react';
import { Link } from 'react-router';
import { useData } from '../../app/data';
import { useSettings } from '../../app/hooks';
import { logicalDateOf, useHabits, useTasks } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { addDays, weekStart } from '../../domain/dates';
import { dayProgress, habitDay, taskBuckets, type TaskLike } from '../../domain/daily';
import { cx } from '../../ui/cx';
import { TextInput } from '../../ui/Field';
import { PageHeader } from '../../ui/Layout';
import { Ring } from '../../ui/Ring';
import { formatLongDate } from '../../ui/format';
import { BackupBanner } from '../backup/BackupBanner';
import { HabitCheck } from '../habits/HabitCheck';
import { TaskItem } from '../tasks/TaskItem';
import { TODAY_EXTRA_SECTIONS } from './sections';

const greeting = (h: number) => (h >= 18 || h < 5 ? 'Bonsoir' : 'Bonjour');
const WEEKDAY = new Intl.DateTimeFormat('fr-FR', { weekday: 'narrow', timeZone: 'UTC' });

export function TodaySection({ title, action, children }: { title: string; action?: ReactNode; children: ReactNode }) {
  return (
    <section className="border-t border-line pt-6 pb-8">
      <div className="flex items-baseline justify-between gap-4"><h2 className="text-[22px]">{title}</h2>{action}</div>
      <div className="mt-3">{children}</div>
    </section>
  );
}

/** Aujourd'hui (fusion Dashboard + Today, §12.2) : progression en mots, ruban de la semaine, habitudes, tâches. */
export function TodayPage() {
  const settings = useSettings();
  const today = useToday();
  const { repo } = useData();
  const habits = useHabits(settings?.dayStartHour ?? 0);
  const tasks = useTasks() as (Row & TaskLike)[] | undefined;
  const [newTask, setNewTask] = useState('');
  if (!settings || !habits || !tasks) return null;
  const ws = settings.weekStartsOn;
  const name = settings.displayName.trim();
  const live = habits.filter(h => !h.habit.archivedAt && habitDay(h.rule, h.logs, today.date, ws).state !== 'inactive');
  const days = live.map(h => ({ h, day: habitDay(h.rule, h.logs, today.date, ws) }));
  const progress = dayProgress(days.map(d => d.day));
  const expectedFirst = [...days].sort((a, b) => Number(a.day.state === 'rest' || a.day.state === 'off') - Number(b.day.state === 'rest' || b.day.state === 'off'));
  const buckets = taskBuckets(tasks, today.date, t => !!t.completedAt && logicalDateOf(t.completedAt, settings.dayStartHour) === today.date);
  const week = Array.from({ length: 7 }, (_, i) => addDays(weekStart(today.date, ws), i));

  const addTask = async (e: FormEvent) => {
    e.preventDefault();
    if (!newTask.trim()) return;
    await repo.create('tasks', { title: newTask.trim(), status: 'todo', priority: 'normal', plannedDate: today.date, dueDate: null, timeBlock: null, areaId: null, goalId: null, milestoneId: null, completedAt: null, order: Date.now(), checklist: [] });
    setNewTask('');
  };

  return (
    <>
      <PageHeader eyebrow={formatLongDate(today.date)} title={`${greeting(today.now.getHours())}${name ? `, ${name}` : ''}`} />
      <div className="mb-6 space-y-4"><BackupBanner settings={settings} now={today.now} /></div>

      {live.length > 0 && (
        <div className="mb-8 flex flex-wrap items-center gap-x-8 gap-y-5">
          <div className="flex items-center gap-4">
            <Ring value={progress.expected ? progress.done / progress.expected : 0} />
            <p className="text-[17px]" aria-live="polite">
              {progress.expected === 0 ? 'Aucune habitude attendue aujourd\'hui.' : <><strong className="font-medium tabular">{progress.done} habitude{progress.done > 1 ? 's' : ''} sur {progress.expected}</strong>{progress.done === progress.expected ? ' — c\'est fait pour aujourd\'hui.' : ''}</>}
            </p>
          </div>
          <ol className="flex gap-1.5" aria-label="Ta semaine">
            {week.map(d => {
              const p = dayProgress(live.map(h => habitDay(h.rule, h.logs, d, ws)));
              const ratio = p.expected ? p.done / p.expected : 0;
              const future = d > today.date;
              return (
                <li key={d} className="flex flex-col items-center gap-1" aria-label={`${formatLongDate(d)} : ${future ? 'à venir' : p.expected ? `${p.done} sur ${p.expected}` : 'rien d\'attendu'}`}>
                  <span className={cx('text-xs', d === today.date ? 'font-medium text-ink' : 'text-ink-soft')} aria-hidden>{WEEKDAY.format(new Date(`${d}T00:00:00Z`))}</span>
                  <span aria-hidden className={cx('size-7 rounded-full border', d === today.date ? 'border-ink-soft' : 'border-line', future && 'border-dashed')}
                    style={!future && p.expected ? { background: `conic-gradient(var(--lo-sage) ${ratio * 360}deg, var(--lo-sunken) 0)` } : undefined} />
                </li>
              );
            })}
          </ol>
        </div>
      )}

      <TodaySection title="Habitudes" action={<Link to="/habitudes" className="text-sm text-sage-deep underline underline-offset-4">Toutes</Link>}>
        {live.length === 0 ? (
          <p className="text-ink-soft">Aucune habitude pour l'instant. <Link to="/habitudes" className="text-sage-deep underline underline-offset-4">En créer une</Link></p>
        ) : (
          <ul className="divide-y divide-line" aria-label="Habitudes du jour">
            {expectedFirst.map(({ h }) => <li key={h.habit.id}><HabitCheck item={h} date={today.date} weekStartsOn={ws} link={c => <Link to={`/habitudes/${h.habit.id}`}>{c}</Link>} /></li>)}
          </ul>
        )}
      </TodaySection>

      <TodaySection title="Tâches" action={<Link to="/taches" className="text-sm text-sage-deep underline underline-offset-4">Toutes</Link>}>
        <form onSubmit={addTask} className="mb-2">
          <TextInput aria-label="Ajouter une tâche pour aujourd'hui" placeholder="Ajouter une tâche pour aujourd'hui…" value={newTask} maxLength={200} onChange={e => setNewTask(e.target.value)} />
        </form>
        {buckets.today.length === 0 && buckets.leftover.length === 0 && <p className="py-2 text-ink-soft">Rien de prévu. Profite, ou ajoute une tâche.</p>}
        {buckets.today.length > 0 && (
          <ul className="divide-y divide-line" aria-label="Tâches du jour">
            {buckets.today.map(t => <li key={t.id}><TaskItem task={t} overdue={buckets.overdue.has(t.id)} /></li>)}
          </ul>
        )}
        {buckets.leftover.length > 0 && (
          <div className="mt-6">
            <h3 className="font-sans text-[15px] font-medium text-ink-soft">Reste d'hier et d'avant</h3>
            <p className="text-sm text-ink-soft">Rien n'est déplacé sans toi : reporte, fais ou abandonne chaque tâche.</p>
            <ul className="mt-1 divide-y divide-line" aria-label="Reste d'hier">
              {buckets.leftover.map(t => <li key={t.id}><TaskItem task={t} overdue={buckets.overdue.has(t.id)} showDate /></li>)}
            </ul>
          </div>
        )}
      </TodaySection>

      {TODAY_EXTRA_SECTIONS.map(S => <S key={S.name} />)}
    </>
  );
}
