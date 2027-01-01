import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router';
import { useData } from '../../app/data';
import { HORIZON_LABEL, STATUS_LABEL, useGoals } from '../../app/goalQueries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { EXAM_STATUS_LABEL, examStatus, inDaysText, type AttemptLike } from '../../domain/goals';
import { diffDays } from '../../domain/dates';
import { Button } from '../../ui/Button';
import { ConfirmDialog } from '../../ui/ConfirmDialog';
import { Sheet } from '../../ui/Dialog';
import { Field, TextArea, TextInput } from '../../ui/Field';
import { Banner, Meta, PageHeader, Section } from '../../ui/Layout';
import { ProgressBar } from '../../ui/Progress';
import { cx } from '../../ui/cx';
import { formatLongDate } from '../../ui/format';
import { TaskForm } from '../tasks/TaskForm';
import { TaskItem, shortDate } from '../tasks/TaskItem';
import { GoalForm } from './GoalForm';
import { MilestoneSheet, OUTCOME_LABEL } from './MilestoneSheet';

const FIELD_LABEL: Record<string, string> = { baseline: 'Point de départ', target: 'Cible', unit: 'Unité', progressMode: 'Mode de suivi' };
const MODE_LABEL: Record<string, string> = { milestones: 'par étapes', metric: 'par une mesure', manual: 'estimation en %' };

export function GoalDetail() {
  const { id } = useParams();
  const { repo } = useData();
  const today = useToday();
  const navigate = useNavigate();
  const goals = useGoals();
  const linked = useLiveQuery(async () => ({
    tasks: (await repo.listActive('tasks')).filter(t => t.goalId === id),
    habits: (await repo.listActive('habits')).filter(h => h.goalId === id),
    revisions: (await repo.listActive('goalRevisions')).filter(r => r.goalId === id).sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1)),
  }), [repo, id]);
  const [editing, setEditing] = useState(false);
  const [msEdit, setMsEdit] = useState<Row | 'new' | null>(null);
  const [taskFor, setTaskFor] = useState<Row | null>(null);
  const [closing, setClosing] = useState<'achieved' | 'released' | null>(null);
  const [closingNote, setClosingNote] = useState('');
  const [deleting, setDeleting] = useState(false);
  const [checkin, setCheckin] = useState({ date: today.date, value: '' });
  if (!goals || !linked) return null;
  const v = goals.find(g => g.goal.id === id);
  if (!v) return <><PageHeader title="Objectif introuvable" /><Link className="text-sage-deep underline underline-offset-4" to="/objectifs">Retour aux objectifs</Link></>;
  const { goal, milestones, checkins, progress } = v;
  const status = String(goal.status);
  const metric = goal.metric as { unit: string; source: string; decimals: number } | null;
  const usesCheckins = goal.progressMode === 'manual' || (goal.progressMode === 'metric' && metric?.source === 'checkins');
  const tasksOf = (mid: string | null) => linked.tasks.filter(t => (t.milestoneId ?? null) === mid && t.status !== 'cancelled');

  const addCheckin = async () => {
    const value = Number(checkin.value.replace(',', '.'));
    if (!checkin.value || !Number.isFinite(value)) return;
    await repo.create('goalCheckins', { goalId: goal.id, date: checkin.date, value });
    setCheckin({ date: today.date, value: '' });
  };

  return (
    <>
      <PageHeader eyebrow={`Objectif · ${STATUS_LABEL[status]} · ${HORIZON_LABEL[String(goal.horizon)]}`} title={String(goal.title)}>
        {goal.why ? <p className="max-w-[62ch]">{String(goal.why)}</p> : null}
      </PageHeader>

      <div className="mb-6 max-w-xl">
        <ProgressBar ratio={progress.ratio} label={progress.text} />
        <p className="mt-2 text-[17px] tabular">{progress.text}</p>
        {!!goal.targetDate && <p className="text-sm text-ink-soft">Échéance : {formatLongDate(String(goal.targetDate))} ({inDaysText(diffDays(today.date, String(goal.targetDate)))})</p>}
      </div>
      {progress.reached && status === 'active' && (
        <div className="mb-6"><Banner tone="ok" action={<Button size="sm" variant="primary" onClick={() => setClosing('achieved')}>Marquer comme atteint</Button>}>La cible est atteinte. Veux-tu clore cet objectif ?</Banner></div>
      )}
      <div className="mb-8 flex flex-wrap gap-3">
        <Button onClick={() => setEditing(true)}>Modifier</Button>
        {status === 'active' && <Button variant="quiet" onClick={() => repo.update('goals', goal.id, { status: 'paused' })}>Mettre en pause</Button>}
        {status === 'paused' && <Button variant="quiet" onClick={() => repo.update('goals', goal.id, { status: 'active' })}>Reprendre</Button>}
        {(status === 'active' || status === 'paused') && <>
          <Button variant="quiet" onClick={() => setClosing('achieved')}>Atteint</Button>
          <Button variant="quiet" onClick={() => setClosing('released')}>Libérer</Button>
        </>}
        {(status === 'achieved' || status === 'released') && <Button variant="quiet" onClick={() => repo.update('goals', goal.id, { status: 'active', closedAt: null })}>Rouvrir</Button>}
        <Button variant="quiet" onClick={() => setDeleting(true)}>Supprimer</Button>
      </div>
      {goal.closingNote && <p className="mb-8 max-w-[62ch] text-ink-soft">Note de clôture : {String(goal.closingNote)}</p>}

      <Section id="etapes" title="Étapes" description={goal.progressMode === 'milestones' ? 'La progression est le nombre d\'étapes faites.' : undefined}>
        {milestones.length === 0 && <p className="mb-4 text-ink-soft">Aucune étape.</p>}
        <ul className="divide-y divide-line border-y border-line" aria-label="Étapes de l'objectif">
          {milestones.map(m => {
            const exam = m.kind === 'exam';
            const st = exam ? examStatus(m as unknown as { doneAt: string | null; attempts: AttemptLike[] }) : m.doneAt ? 'validated' : 'todo';
            const ts = tasksOf(m.id);
            const attempts = (m.attempts as { id: string; session: string; outcome: keyof typeof OUTCOME_LABEL; score: number | null; scoreMax: number | null }[]) ?? [];
            return (
              <li key={m.id} className="py-4">
                <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
                  <button type="button" role="checkbox" aria-checked={!!m.doneAt} aria-label={`${String(m.title)} : ${m.doneAt ? 'faite' : 'à faire'}`}
                    onClick={() => repo.update('milestones', m.id, { doneAt: m.doneAt ? null : new Date().toISOString() })}
                    className={cx('grid size-11 shrink-0 cursor-pointer place-items-center rounded-full')}>
                    <span className={cx('size-5 rounded-full border-2', m.doneAt ? 'border-sage bg-sage' : 'border-sage-mid')} />
                  </button>
                  <button type="button" className="min-w-0 flex-1 cursor-pointer text-left" onClick={() => setMsEdit(m)}>
                    <span className={cx('block text-ink', !!m.doneAt && 'text-ink-soft line-through')}>{String(m.title)}</span>
                    <span className="block text-sm text-ink-soft">
                      {exam && <span className={cx('mr-2 rounded-full px-2 py-0.5 text-xs', st === 'validated' ? 'bg-sage-soft text-sage-deep' : st === 'retake' ? 'bg-clay/10 text-clay' : 'bg-sunken text-ink')}>{EXAM_STATUS_LABEL[st]}</span>}
                      {m.dueDate ? `${shortDate(String(m.dueDate))} (${inDaysText(diffDays(today.date, String(m.dueDate)))})` : 'sans échéance'}
                      {ts.length > 0 && ` · ${ts.filter(t => t.status === 'done').length} tâche(s) faite(s), ${ts.filter(t => t.status === 'todo').length} restante(s)`}
                    </span>
                  </button>
                  <Button size="sm" variant="quiet" onClick={() => setTaskFor(m)}>+ Tâche</Button>
                </div>
                {exam && attempts.length > 0 && (
                  <ul className="mt-1 pl-14 text-sm text-ink-soft">
                    {attempts.map(a => <li key={a.id}>{a.session} : {OUTCOME_LABEL[a.outcome]}{a.score !== null ? ` — ${String(a.score).replace('.', ',')}${a.scoreMax ? ` / ${a.scoreMax}` : ''}` : ''}</li>)}
                  </ul>
                )}
              </li>
            );
          })}
        </ul>
        <div className="mt-4"><Button onClick={() => setMsEdit('new')}>Ajouter une étape</Button></div>
      </Section>

      {goal.progressMode !== 'milestones' && (
        <Section id="mesures" title={goal.progressMode === 'manual' ? 'Estimations' : 'Mesures'}
          description={!usesCheckins ? <>Les mesures viennent de ton poids, dans <Link className="text-sage-deep underline underline-offset-4" to="/sante">Santé</Link>.</> : undefined}>
          {usesCheckins && (
            <form className="mb-4 flex flex-wrap items-end gap-3" onSubmit={e => { e.preventDefault(); void addCheckin(); }}>
              <Field label="Date">{id2 => <TextInput id={id2} type="date" value={checkin.date} max={today.date} onChange={e => setCheckin({ ...checkin, date: e.target.value })} />}</Field>
              <Field label={goal.progressMode === 'manual' ? 'Avancement (%)' : `Valeur (${metric?.unit ?? ''})`}>{id2 => <TextInput id={id2} inputMode="decimal" value={checkin.value} onChange={e => setCheckin({ ...checkin, value: e.target.value })} className="max-w-36" />}</Field>
              <Button type="submit" disabled={!checkin.value}>Enregistrer la mesure</Button>
            </form>
          )}
          {usesCheckins && (checkins.length === 0 ? <p className="text-ink-soft">Pas encore de mesure.</p> : (
            <dl>{checkins.slice(0, 20).map(c => <Meta key={c.id} label={formatLongDate(String(c.date))}>{String(c.value).replace('.', ',')} {goal.progressMode === 'manual' ? '%' : metric?.unit}</Meta>)}</dl>
          ))}
        </Section>
      )}

      <Section id="lie" title="Tâches et habitudes liées">
        {linked.habits.length === 0 && linked.tasks.length === 0 && <p className="text-ink-soft">Rien n'est encore lié. Choisis cet objectif dans une tâche ou une habitude.</p>}
        {linked.habits.length > 0 && <ul className="mb-4 space-y-1">{linked.habits.map(h => <li key={h.id}><Link className="text-sage-deep underline underline-offset-4" to={`/habitudes/${h.id}`}>{String(h.title)}</Link></li>)}</ul>}
        {tasksOf(null).length > 0 && <ul className="divide-y divide-line border-y border-line">{tasksOf(null).map(t => <li key={t.id}><TaskItem task={t} showDate /></li>)}</ul>}
        <div className="mt-4"><Button size="sm" onClick={() => setTaskFor(goal)}>Ajouter une tâche</Button></div>
      </Section>

      {linked.revisions.length > 0 && (
        <Section id="revisions" title="Historique des changements">
          <ul className="space-y-2 text-[15px]">
            {linked.revisions.map(r => (
              <li key={r.id}>{formatLongDate(String(r.date))} — {FIELD_LABEL[String(r.field)]} : {r.field === 'progressMode' ? `${MODE_LABEL[String(r.from)]} → ${MODE_LABEL[String(r.to)]}` : `${String(r.from)} → ${String(r.to)}`}{r.reason ? ` (${String(r.reason)})` : ''}</li>
            ))}
          </ul>
        </Section>
      )}

      {editing && <GoalForm open onOpenChange={setEditing} goal={goal} hasCheckins={checkins.length > 0} />}
      {msEdit && <MilestoneSheet open onOpenChange={o => !o && setMsEdit(null)} goalId={goal.id} milestone={msEdit === 'new' ? undefined : msEdit} order={milestones.length} />}
      {taskFor && <TaskForm open onOpenChange={o => !o && setTaskFor(null)} defaults={{ goalId: goal.id, milestoneId: taskFor.id === goal.id ? null : taskFor.id, areaId: goal.areaId }} />}
      <Sheet open={!!closing} onOpenChange={o => !o && setClosing(null)} title={closing === 'achieved' ? 'Objectif atteint' : 'Libérer cet objectif'}
        description={closing === 'released' ? 'Libérer, c\'est décider en conscience de ne plus poursuivre. Ce n\'est pas un échec.' : 'Bravo. Tu peux noter ce que tu retiens.'}
        footer={<><Button variant="quiet" onClick={() => setClosing(null)}>Annuler</Button><Button variant="primary" onClick={async () => { await repo.update('goals', goal.id, { status: closing, closedAt: new Date().toISOString(), closingNote: closingNote.trim() || undefined }); setClosing(null); }}>Confirmer</Button></>}>
        <Field label="Note (facultatif)">{id2 => <TextArea id={id2} value={closingNote} maxLength={2000} onChange={e => setClosingNote(e.target.value)} />}</Field>
      </Sheet>
      <ConfirmDialog open={deleting} onOpenChange={setDeleting} title="Mettre cet objectif à la corbeille ?"
        description="L'objectif part à la corbeille avec ses étapes et ses mesures. Les tâches et habitudes liées sont gardées, et le lien est restauré avec lui."
        confirmLabel="Mettre à la corbeille" onConfirm={async () => { await repo.softDelete('goals', goal.id); navigate('/objectifs'); }} />
    </>
  );
}
