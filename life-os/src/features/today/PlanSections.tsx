import { useLiveQuery } from 'dexie-react-hooks';
import { Link } from 'react-router';
import { useData } from '../../app/data';
import { useGoals } from '../../app/goalQueries';
import { useToday } from '../../app/today';
import { upcoming, type EventLike } from '../../domain/calendar';
import { inDaysText, upcomingDeadlines } from '../../domain/goals';
import { deviceTimeZone } from '../../domain/timezones';
import { formatLongDate } from '../../ui/format';
import { cx } from '../../ui/cx';
import { GoalRow } from '../goals/GoalsPage';
import { TodaySection } from './TodayPage';

const more = (to: string, label = 'Tout voir') => <Link to={to} className="text-sm text-sage-deep underline underline-offset-4">{label}</Link>;

/** Échéances : étapes non faites des objectifs actifs dans les 30 jours, retards compris (§7.3). */
export function DeadlinesSection() {
  const goals = useGoals();
  const today = useToday();
  if (!goals) return null;
  const active = goals.filter(g => g.goal.status === 'active');
  const title = new Map(active.map(g => [g.goal.id, String(g.goal.title)]));
  const list = upcomingDeadlines(active.flatMap(g => g.milestones).map(m => ({ ...m, title: String(m.title), goalId: String(m.goalId), dueDate: (m.dueDate as string | null) ?? null, doneAt: (m.doneAt as string | null) ?? null })), new Set(title.keys()), today.date);
  if (!list.length) return null;
  return (
    <TodaySection title="Échéances" action={more('/objectifs', 'Objectifs')}>
      <ul className="divide-y divide-line border-y border-line" aria-label="Échéances à venir">
        {list.slice(0, 5).map(m => (
          <li key={m.id}>
            <Link to={`/objectifs/${m.goalId}`} className="flex flex-wrap items-baseline justify-between gap-x-4 py-3 hover:bg-sunken/40">
              <span><span className="text-ink">{m.title}</span> <span className="text-sm text-ink-soft">· {title.get(m.goalId)}</span></span>
              <span className={cx('text-sm tabular', m.inDays < 0 ? 'text-clay' : 'text-ink-soft')}>{m.inDays < 0 ? `en retard, ${inDaysText(m.inDays)}` : inDaysText(m.inDays)}</span>
            </Link>
          </li>
        ))}
      </ul>
    </TodaySection>
  );
}

/** À venir : les prochains événements par instant réel (§6.2). */
export function UpcomingSection() {
  const { repo } = useData();
  const today = useToday();
  const events = useLiveQuery(() => repo.listActive('events'), [repo]);
  if (!events) return null;
  const next = upcoming(events as unknown as (EventLike & { id: string; title: string })[], today.now.getTime(), 4);
  if (!next.length) return null;
  return (
    <TodaySection title="À venir" action={more('/calendrier', 'Calendrier')}>
      <ul className="divide-y divide-line border-y border-line" aria-label="Prochains événements">
        {next.map(e => (
          <li key={e.id} className="flex flex-col gap-x-4 py-3 sm:flex-row sm:items-baseline">
            <span className="shrink-0 text-sm text-ink-soft first-letter:uppercase sm:w-64">{e.date === today.date ? 'Aujourd\'hui' : formatLongDate(e.date)}{e.allDay ? '' : ` · ${e.start}`}{e.timeZone !== deviceTimeZone() ? ` (${e.timeZone})` : ''}</span>
            <span className="text-ink">{e.title}</span>
          </li>
        ))}
      </ul>
    </TodaySection>
  );
}

/** Objectifs actifs (3 au plus). */
export function GoalsSection() {
  const goals = useGoals();
  if (!goals) return null;
  const active = goals.filter(g => g.goal.status === 'active').slice(0, 3);
  if (!active.length) return null;
  return (
    <TodaySection title="Objectifs" action={more('/objectifs')}>
      <ul className="divide-y divide-line border-y border-line" aria-label="Objectifs actifs">{active.map(v => <li key={v.goal.id}><GoalRow v={v} /></li>)}</ul>
    </TodaySection>
  );
}
