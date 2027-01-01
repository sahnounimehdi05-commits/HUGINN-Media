import { useState } from 'react';
import { useSettings } from '../../app/hooks';
import { logicalDateOf, useTasks } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { addDays } from '../../domain/dates';
import { sortTasks, type TaskLike } from '../../domain/daily';
import { Button } from '../../ui/Button';
import { PageHeader } from '../../ui/Layout';
import { TaskForm } from './TaskForm';
import { TaskItem } from './TaskItem';

type T = Row & TaskLike;

function Group({ title, tasks, overdue, showDate = true }: { title: string; tasks: T[]; overdue?: Set<string>; showDate?: boolean }) {
  if (!tasks.length) return null;
  return (
    <section className="mb-8">
      <h2 className="text-[20px]">{title} <span className="font-sans text-base text-ink-soft tabular">· {tasks.length}</span></h2>
      <ul className="mt-2 divide-y divide-line border-y border-line">
        {tasks.map(t => <li key={t.id}><TaskItem task={t} overdue={overdue?.has(t.id)} showDate={showDate} /></li>)}
      </ul>
    </section>
  );
}

/** Toutes les tâches, regroupées. Aucune tâche n'est déplacée automatiquement. */
export function TasksPage() {
  const settings = useSettings();
  const today = useToday();
  const tasks = useTasks() as T[] | undefined;
  const [creating, setCreating] = useState(false);
  if (!tasks || !settings) return null;
  const d = today.date;
  const todo = tasks.filter(t => t.status === 'todo');
  const overdue = new Set(todo.filter(t => t.dueDate && t.dueDate < d).map(t => t.id));
  const recentLimit = addDays(d, -14);
  return (
    <>
      <PageHeader title="Tâches" />
      <div className="mb-8"><Button variant="primary" onClick={() => setCreating(true)}>Nouvelle tâche</Button></div>
      {tasks.length === 0 && <p className="rounded-lg border border-dashed border-line px-6 py-10 text-center text-ink-soft">Aucune tâche.</p>}
      <Group title="Passées, pas encore faites" tasks={sortTasks(todo.filter(t => t.plannedDate && t.plannedDate < d))} overdue={overdue} />
      <Group title="Aujourd'hui" tasks={sortTasks(todo.filter(t => t.plannedDate === d || (!t.plannedDate && t.dueDate === d)))} overdue={overdue} showDate={false} />
      <Group title="À venir" tasks={[...todo.filter(t => t.plannedDate && t.plannedDate > d)].sort((a, b) => (a.plannedDate! < b.plannedDate! ? -1 : 1))} overdue={overdue} />
      <Group title="Sans date" tasks={sortTasks(todo.filter(t => !t.plannedDate && t.dueDate !== d))} overdue={overdue} />
      <Group title="Faites ces 14 derniers jours" tasks={tasks.filter(t => t.status === 'done' && t.completedAt && logicalDateOf(t.completedAt, settings.dayStartHour) >= recentLimit).sort((a, b) => (a.completedAt! < b.completedAt! ? 1 : -1))} />
      <Group title="Abandonnées" tasks={tasks.filter(t => t.status === 'cancelled')} />
      {creating && <TaskForm open onOpenChange={setCreating} />}
    </>
  );
}
