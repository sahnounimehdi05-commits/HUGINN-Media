import { useState } from 'react';
import { Link } from 'react-router';
import { HORIZON_LABEL, STATUS_LABEL, useGoals, type GoalView } from '../../app/goalQueries';
import { Button } from '../../ui/Button';
import { PageHeader } from '../../ui/Layout';
import { ProgressBar } from '../../ui/Progress';
import { shortDate } from '../tasks/TaskItem';
import { GoalForm } from './GoalForm';

export function GoalRow({ v }: { v: GoalView }) {
  return (
    <Link to={`/objectifs/${v.goal.id}`} className="block py-4 hover:bg-sunken/40">
      <div className="flex flex-wrap items-baseline justify-between gap-x-4">
        <span className="text-[17px] text-ink">{String(v.goal.title)}</span>
        <span className="text-sm text-ink-soft">{HORIZON_LABEL[String(v.goal.horizon)]}{v.goal.targetDate ? ` · pour le ${shortDate(String(v.goal.targetDate))}` : ''}</span>
      </div>
      <div className="mt-2"><ProgressBar ratio={v.progress.ratio} label={v.progress.text} /></div>
      <p className="mt-1 text-sm text-ink-soft tabular">{v.progress.text}</p>
    </Link>
  );
}

export function GoalsPage() {
  const goals = useGoals();
  const [creating, setCreating] = useState(false);
  if (!goals) return null;
  const groups = (['active', 'paused', 'achieved', 'released'] as const).map(s => ({ s, list: goals.filter(g => g.goal.status === s) }));
  return (
    <>
      <PageHeader title="Objectifs">Peu d'objectifs, bien suivis : 3 actifs à la fois, c'est déjà beaucoup.</PageHeader>
      <div className="mb-8"><Button variant="primary" onClick={() => setCreating(true)}>Nouvel objectif</Button></div>
      {goals.length === 0 && <p className="rounded-lg border border-dashed border-line px-6 py-10 text-center text-ink-soft">Aucun objectif pour l'instant.</p>}
      {groups.map(({ s, list }) => list.length > 0 && (
        <section key={s} className="mb-8">
          <h2 className="text-[20px]">{STATUS_LABEL[s]}</h2>
          <ul className="mt-2 divide-y divide-line border-y border-line" aria-label={`Objectifs ${STATUS_LABEL[s]!.toLowerCase()}`}>
            {list.map(v => <li key={v.goal.id}><GoalRow v={v} /></li>)}
          </ul>
        </section>
      ))}
      {creating && <GoalForm open onOpenChange={setCreating} />}
    </>
  );
}
