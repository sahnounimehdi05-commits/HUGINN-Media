import { Check, Clock, MoreHorizontal } from 'lucide-react';
import { useState } from 'react';
import { useData } from '../../app/data';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { postponeTo } from '../../domain/daily';
import { cx } from '../../ui/cx';
import { Button } from '../../ui/Button';
import { Sheet } from '../../ui/Dialog';
import { TaskForm } from './TaskForm';

const dateShort = new Intl.DateTimeFormat('fr-FR', { day: 'numeric', month: 'short', timeZone: 'UTC' });
export const shortDate = (ld: string) => dateShort.format(new Date(`${ld}T00:00:00Z`));

/** Une tâche : case à cocher, infos, et actions (report en un geste, modifier, annuler, supprimer). */
export function TaskItem({ task, overdue, showDate }: { task: Row; overdue?: boolean; showDate?: boolean }) {
  const { repo } = useData();
  const today = useToday();
  const [menu, setMenu] = useState(false);
  const [editing, setEditing] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const done = task.status === 'done';
  const title = String(task.title);
  const tb = task.timeBlock as { start: string; durationMin: number } | null;
  const checklist = (task.checklist as { done: boolean }[]) ?? [];
  const meta = [
    tb ? `${tb.start} · ${tb.durationMin} min` : null,
    showDate && task.plannedDate ? shortDate(task.plannedDate as string) : null,
    task.dueDate ? `échéance ${shortDate(task.dueDate as string)}` : null,
    checklist.length ? `${checklist.filter(c => c.done).length}/${checklist.length}` : null,
  ].filter(Boolean).join(' · ');
  const toggle = () => repo.update('tasks', task.id, done ? { status: 'todo', completedAt: null } : { status: 'done', completedAt: new Date().toISOString() });
  const postpone = async (when: 'today' | 'tomorrow' | 'next-week') => {
    const d = postponeTo(today.date, when);
    await repo.update('tasks', task.id, { plannedDate: d });
    setMenu(false);
  };

  return (
    <div className="flex min-h-14 items-center gap-3 py-1.5">
      <button type="button" role="checkbox" aria-checked={done} aria-label={`${title} : ${done ? 'faite' : 'à faire'}`} onClick={toggle}
        className={cx('grid size-11 shrink-0 cursor-pointer place-items-center rounded-full', done ? 'text-on-sage' : 'text-transparent')}>
        <span className={cx('grid size-6 place-items-center rounded-[7px] border-2', done ? 'border-sage bg-sage' : 'border-sage-mid hover:bg-sage-soft')}><Check size={15} strokeWidth={3} aria-hidden /></span>
      </button>
      <div className="min-w-0 flex-1">
        <span className={cx('block truncate', done ? 'text-ink-soft line-through' : 'text-ink')}>
          {task.priority === 'high' && !done && <span className="mr-1.5 text-clay" title="Priorité haute">●<span className="sr-only">priorité haute, </span></span>}
          {title}
        </span>
        {(meta || overdue) && (
          <span className="flex items-center gap-1.5 text-sm text-ink-soft tabular">
            {tb && <Clock size={13} aria-hidden />}{meta}{overdue && <span className="text-clay">{meta ? ' · ' : ''}en retard</span>}
          </span>
        )}
      </div>
      <button type="button" aria-label={`Actions pour ${title}`} onClick={() => setMenu(true)} className="grid size-11 shrink-0 cursor-pointer place-items-center rounded-full text-ink-soft hover:bg-sunken"><MoreHorizontal size={18} aria-hidden /></button>
      <Sheet open={menu} onOpenChange={o => { setMenu(o); setConfirmDelete(false); }} title={title}>
        <div className="grid gap-2 pb-2">
          {!done && task.plannedDate !== today.date && <Button onClick={() => postpone('today')}>Faire aujourd'hui</Button>}
          {!done && <Button onClick={() => postpone('tomorrow')}>Reporter à demain</Button>}
          {!done && <Button onClick={() => postpone('next-week')}>Reporter d'une semaine</Button>}
          <Button onClick={() => { setMenu(false); setEditing(true); }}>Modifier</Button>
          {task.status !== 'cancelled'
            ? <Button variant="quiet" onClick={async () => { await repo.update('tasks', task.id, { status: 'cancelled', completedAt: null }); setMenu(false); }}>Abandonner (garder une trace)</Button>
            : <Button variant="quiet" onClick={async () => { await repo.update('tasks', task.id, { status: 'todo' }); setMenu(false); }}>Rétablir</Button>}
          {!confirmDelete
            ? <Button variant="danger" onClick={() => setConfirmDelete(true)}>Mettre à la corbeille…</Button>
            : <Button variant="danger" onClick={async () => { await repo.softDelete('tasks', task.id); setMenu(false); }}>Confirmer : mettre à la corbeille</Button>}
        </div>
      </Sheet>
      {editing && <TaskForm open onOpenChange={setEditing} task={task} />}
    </div>
  );
}
