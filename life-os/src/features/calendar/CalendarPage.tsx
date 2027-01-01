import { useLiveQuery } from 'dexie-react-hooks';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import { useState } from 'react';
import { Link, useSearchParams } from 'react-router';
import { useData } from '../../app/data';
import { useSettings } from '../../app/hooks';
import { useAreas, useTasks } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { addMonths, blockEnd, monthGrid, occursOn, sortForDay, weekDates, type EventLike } from '../../domain/calendar';
import { addDays, type LocalDate } from '../../domain/dates';
import { deviceTimeZone } from '../../domain/timezones';
import { Button } from '../../ui/Button';
import { Select } from '../../ui/Field';
import { PageHeader } from '../../ui/Layout';
import { cx } from '../../ui/cx';
import { formatLongDate } from '../../ui/format';
import { TaskForm } from '../tasks/TaskForm';
import { TaskItem } from '../tasks/TaskItem';
import { EventForm } from './EventForm';

type View = 'jour' | 'semaine' | 'mois';
const monthFmt = new Intl.DateTimeFormat('fr-FR', { month: 'long', year: 'numeric', timeZone: 'UTC' });
const dayFmt = new Intl.DateTimeFormat('fr-FR', { weekday: 'short', day: 'numeric', timeZone: 'UTC' });
const toDate = (d: LocalDate) => new Date(`${d}T12:00:00Z`);

interface DayData { events: Row[]; tasks: Row[]; deadlines: { m: Row; goal: Row }[] }

/** Calendrier : événements (date civile + heure murale), tâches datées et créneaux, échéances d'étapes. */
export function CalendarPage() {
  const { repo } = useData();
  const today = useToday();
  const settings = useSettings();
  const areas = useAreas();
  const allTasks = useTasks();
  const [params, setParams] = useSearchParams();
  const view = (params.get('vue') as View) || 'semaine';
  const cursor = params.get('date') || today.date;
  const area = params.get('domaine') || '';
  const data = useLiveQuery(async () => ({
    events: await repo.listActive('events'),
    milestones: await repo.listActive('milestones'),
    goals: await repo.listActive('goals'),
  }), [repo]);
  const [eventEdit, setEventEdit] = useState<Row | { date: LocalDate } | null>(null);
  const [taskNew, setTaskNew] = useState<LocalDate | null>(null);
  if (!data || !settings || !allTasks || !areas) return null;
  const ws = settings.weekStartsOn;
  const set = (p: Record<string, string>) => setParams(prev => { const n = new URLSearchParams(prev); for (const [k, v] of Object.entries(p)) v ? n.set(k, v) : n.delete(k); return n; }, { replace: true });
  const inArea = (r: Row) => !area || r.areaId === area;
  const goalById = new Map(data.goals.map(g => [g.id, g]));
  const dayData = (d: LocalDate): DayData => ({
    events: sortForDay(data.events.filter(e => inArea(e) && occursOn(e as unknown as EventLike, d)) as unknown as (Row & EventLike)[]),
    tasks: allTasks.filter(t => inArea(t) && t.status !== 'cancelled' && t.plannedDate === d)
      .sort((a, b) => String((a.timeBlock as { start: string } | null)?.start ?? '99').localeCompare(String((b.timeBlock as { start: string } | null)?.start ?? '99'))),
    deadlines: data.milestones.filter(m => m.dueDate === d && !m.doneAt).flatMap(m => {
      const goal = goalById.get(String(m.goalId));
      return goal && goal.status === 'active' && inArea(goal) ? [{ m, goal }] : [];
    }),
  });
  const step = (n: number) => set({ date: view === 'mois' ? addMonths(cursor, n) : addDays(cursor, view === 'jour' ? n : 7 * n) });
  const week = weekDates(cursor, ws);
  const title = view === 'jour' ? formatLongDate(cursor) : view === 'semaine' ? `Semaine du ${formatLongDate(week[0]!)}` : monthFmt.format(toDate(cursor));

  return (
    <>
      <PageHeader title="Calendrier" />
      <div className="mb-6 flex flex-wrap items-center gap-3">
        <div role="group" aria-label="Vue" className="flex rounded-full border border-line p-1">
          {(['jour', 'semaine', 'mois'] as const).map(v => (
            <button key={v} type="button" aria-pressed={view === v} onClick={() => set({ vue: v })}
              className={cx('min-h-9 cursor-pointer rounded-full px-4 text-[15px] capitalize', view === v ? 'bg-sage-soft text-sage-deep' : 'text-ink-soft hover:text-ink')}>{v}</button>
          ))}
        </div>
        <div className="flex items-center gap-1">
          <button type="button" aria-label="Période précédente" onClick={() => step(-1)} className="grid size-11 cursor-pointer place-items-center rounded-full hover:bg-sunken"><ChevronLeft size={20} aria-hidden /></button>
          <Button size="sm" variant="quiet" onClick={() => set({ date: '' })}>Aujourd'hui</Button>
          <button type="button" aria-label="Période suivante" onClick={() => step(1)} className="grid size-11 cursor-pointer place-items-center rounded-full hover:bg-sunken"><ChevronRight size={20} aria-hidden /></button>
        </div>
        {areas.length > 0 && (
          <Select aria-label="Filtrer par domaine" value={area} onChange={e => set({ domaine: e.target.value })} className="max-w-52">
            <option value="">Tous les domaines</option>{areas.map(a => <option key={a.id} value={a.id}>{String(a.name)}</option>)}
          </Select>
        )}
        <div className="ml-auto flex gap-2">
          <Button size="sm" onClick={() => setTaskNew(view === 'jour' ? cursor : today.date)}>Tâche</Button>
          <Button size="sm" variant="primary" onClick={() => setEventEdit({ date: view === 'jour' ? cursor : today.date })}>Événement</Button>
        </div>
      </div>
      <h2 className="mb-4 text-[22px] first-letter:uppercase" aria-live="polite">{title}</h2>

      {view === 'jour' && <DayView d={cursor} data={dayData(cursor)} onEvent={setEventEdit} />}
      {view === 'semaine' && (
        <div className="space-y-6">
          {week.map(d => {
            const dd = dayData(d);
            const empty = !dd.events.length && !dd.tasks.length && !dd.deadlines.length;
            return (
              <section key={d} aria-label={formatLongDate(d)}>
                <button type="button" onClick={() => set({ vue: 'jour', date: d })} className={cx('mb-1 cursor-pointer text-[15px] font-medium first-letter:uppercase hover:underline', d === today.date ? 'text-sage-deep' : 'text-ink')}>
                  {formatLongDate(d)}{d === today.date ? ' · aujourd\'hui' : ''}
                </button>
                {empty ? <p className="text-sm text-ink-soft">Rien de prévu.</p> : <DayView d={d} data={dd} onEvent={setEventEdit} compact />}
              </section>
            );
          })}
        </div>
      )}
      {view === 'mois' && (
        <div role="grid" aria-label={title} className="overflow-hidden rounded-md border border-line">
          <div role="row" className="grid grid-cols-7 border-b border-line bg-sunken/50 text-center text-xs text-ink-soft">
            {monthGrid(cursor, ws)[0]!.map(d => <div role="columnheader" key={d} className="py-2">{dayFmt.format(toDate(d)).split(' ')[0]}</div>)}
          </div>
          {monthGrid(cursor, ws).map(w => (
            <div role="row" key={w[0]} className="grid grid-cols-7 border-b border-line last:border-b-0">
              {w.map(d => {
                const dd = dayData(d);
                const n = dd.events.length + dd.tasks.length + dd.deadlines.length;
                const other = d.slice(0, 7) !== cursor.slice(0, 7);
                return (
                  <button role="gridcell" key={d} type="button" onClick={() => set({ vue: 'jour', date: d })}
                    aria-label={`${formatLongDate(d)} : ${n ? `${n} élément${n > 1 ? 's' : ''}` : 'rien de prévu'}`}
                    className={cx('min-h-16 cursor-pointer border-r border-line p-1.5 text-left align-top last:border-r-0 hover:bg-sunken/60 sm:min-h-24', other && 'text-ink-soft/60')}>
                    <span className={cx('inline-grid size-7 place-items-center rounded-full text-sm tabular', d === today.date && 'bg-sage text-bg')}>{Number(d.slice(8))}</span>
                    <span className="mt-1 hidden space-y-0.5 sm:block">
                      {dd.deadlines.slice(0, 1).map(x => <span key={x.m.id} className="block truncate text-xs text-clay">⚑ {String(x.m.title)}</span>)}
                      {dd.events.slice(0, 2).map(e => <span key={e.id} className="block truncate text-xs text-ink">{e.allDay ? '' : `${String(e.start)} `}{String(e.title)}</span>)}
                      {n > 3 && <span className="block text-xs text-ink-soft">+{n - 3}</span>}
                    </span>
                    {n > 0 && <span aria-hidden className="mt-1 block size-1.5 rounded-full bg-sage sm:hidden" />}
                  </button>
                );
              })}
            </div>
          ))}
        </div>
      )}
      {eventEdit && <EventForm open onOpenChange={o => !o && setEventEdit(null)} event={'id' in eventEdit ? eventEdit as Row : undefined} defaults={'id' in eventEdit ? undefined : { date: eventEdit.date, timeZone: deviceTimeZone() }} />}
      {taskNew && <TaskForm open onOpenChange={o => !o && setTaskNew(null)} defaults={{ plannedDate: taskNew }} />}
    </>
  );
}

function DayView({ d, data, onEvent, compact }: { d: LocalDate; data: DayData; onEvent: (e: Row) => void; compact?: boolean }) {
  const { events, tasks, deadlines } = data;
  if (!compact && !events.length && !tasks.length && !deadlines.length) return <p className="rounded-lg border border-dashed border-line px-6 py-10 text-center text-ink-soft">Rien de prévu ce jour-là.</p>;
  return (
    <div className="space-y-3">
      {deadlines.length > 0 && (
        <ul aria-label="Échéances" className="space-y-1">
          {deadlines.map(({ m, goal }) => <li key={m.id}><Link to={`/objectifs/${goal.id}`} className="text-[15px] text-clay underline-offset-4 hover:underline">⚑ Échéance : {String(m.title)} <span className="text-ink-soft">· {String(goal.title)}</span></Link></li>)}
        </ul>
      )}
      {events.length > 0 && (
        <ul aria-label="Événements" className="divide-y divide-line border-y border-line">
          {events.map(e => {
            const multi = e.endDate && (e.date !== d || e.endDate !== d);
            const tz = String(e.timeZone) !== deviceTimeZone() ? ` (${String(e.timeZone)})` : '';
            return (
              <li key={e.id}>
                <button type="button" onClick={() => onEvent(e)} className="flex w-full cursor-pointer items-baseline gap-4 py-3 text-left hover:bg-sunken/40">
                  <span className="w-28 shrink-0 text-sm text-ink-soft tabular">{e.allDay ? 'Journée' : `${String(e.start)}${e.end ? `–${String(e.end)}` : ''}`}{tz}</span>
                  <span className="min-w-0"><span className="block text-ink">{String(e.title)}</span>
                    {(!!e.location || !!multi) && <span className="block text-sm text-ink-soft">{[e.location && String(e.location), multi && `jusqu'au ${formatLongDate(String(e.endDate))}`].filter(Boolean).join(' · ')}</span>}
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
      )}
      {tasks.length > 0 && (
        <ul aria-label="Tâches prévues" className="divide-y divide-line border-y border-line">
          {tasks.map(t => {
            const b = t.timeBlock as { start: string; durationMin: number } | null;
            const end = b ? blockEnd(b.start, b.durationMin) : null;
            return <li key={t.id} className="flex items-center gap-2">{b && end && <span className="w-28 shrink-0 text-sm text-ink-soft tabular">{b.start}–{end.time}{end.nextDay ? ' (+1 j)' : ''}</span>}<div className="min-w-0 flex-1"><TaskItem task={t} /></div></li>;
          })}
        </ul>
      )}
    </div>
  );
}
