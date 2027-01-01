import { X } from 'lucide-react';
import { useState } from 'react';
import { useData } from '../../app/data';
import type { Row } from '../../data/db';
import { DataError } from '../../data/errors';
import { Button } from '../../ui/Button';
import { Sheet } from '../../ui/Dialog';
import { Choice, Field, Select, TextInput } from '../../ui/Field';
import { Banner } from '../../ui/Layout';

type Attempt = { id: string; session: string; date: string | null; outcome: 'planned' | 'passed' | 'failed' | 'absent'; score: number | null; scoreMax: number | null; note?: string };
export const OUTCOME_LABEL: Record<Attempt['outcome'], string> = { planned: 'Prévue', passed: 'Réussie', failed: 'Non réussie', absent: 'Absent' };

/**
 * Étape d'un objectif. Une étape « examen » (ex. une UE du DCG) porte ses tentatives.
 * Une tentative réussie PROPOSE de valider l'étape ; rien n'est validé automatiquement (§7.3).
 */
export function MilestoneSheet({ open, onOpenChange, goalId, milestone, order }: { open: boolean; onOpenChange: (o: boolean) => void; goalId: string; milestone?: Row; order: number }) {
  const { repo } = useData();
  const [title, setTitle] = useState(String(milestone?.title ?? ''));
  const [dueDate, setDueDate] = useState(String(milestone?.dueDate ?? ''));
  const [kind, setKind] = useState<'step' | 'exam'>((milestone?.kind as 'step' | 'exam') ?? 'step');
  const [attempts, setAttempts] = useState<Attempt[]>((milestone?.attempts as Attempt[]) ?? []);
  const [doneAt, setDoneAt] = useState<string | null>((milestone?.doneAt as string | null) ?? null);
  const [error, setError] = useState<string | null>(null);
  const lastPassed = attempts.at(-1)?.outcome === 'passed';

  const setAttempt = (id: string, patch: Partial<Attempt>) => setAttempts(attempts.map(a => (a.id === id ? { ...a, ...patch } : a)));
  const save = async () => {
    setError(null);
    const data = { title: title.trim(), dueDate: dueDate || null, kind, attempts: kind === 'exam' ? attempts.map(a => ({ ...a, session: a.session.trim() || 'Session' })) : [], doneAt };
    try {
      if (milestone) await repo.update('milestones', milestone.id, data);
      else await repo.create('milestones', { ...data, goalId, order });
      onOpenChange(false);
    } catch (e) { setError(e instanceof DataError ? e.message : 'Enregistrement impossible.'); }
  };

  return (
    <Sheet open={open} onOpenChange={onOpenChange} title={milestone ? 'Modifier l\'étape' : 'Nouvelle étape'}
      footer={<><Button variant="quiet" onClick={() => onOpenChange(false)}>Annuler</Button><Button variant="primary" disabled={!title.trim()} onClick={save}>Enregistrer</Button></>}>
      <form className="space-y-6 pb-2" onSubmit={e => { e.preventDefault(); void save(); }}>
        <Field label="Étape" error={error}>{(id, d) => <TextInput id={id} aria-describedby={d} value={title} maxLength={200} onChange={e => setTitle(e.target.value)} placeholder="UE 1 — intitulé" autoFocus />}</Field>
        <Choice label="Type" value={kind} onChange={setKind} options={[{ value: 'step', label: 'Étape simple' }, { value: 'exam', label: 'Validée par un examen' }]} />
        <Field label={kind === 'exam' ? 'Date de l\'épreuve (échéance)' : 'Échéance (facultatif)'}>{id => <TextInput id={id} type="date" value={dueDate} onChange={e => setDueDate(e.target.value)} className="max-w-52" />}</Field>
        {kind === 'exam' && (
          <fieldset className="space-y-4">
            <legend className="text-[15px] font-medium">Tentatives</legend>
            {attempts.length === 0 && <p className="text-sm text-ink-soft">Aucune tentative enregistrée.</p>}
            {attempts.map((a, i) => (
              <div key={a.id} className="space-y-3 rounded-md border border-line p-3">
                <div className="flex items-center justify-between"><span className="text-sm text-ink-soft">Tentative {i + 1}</span>
                  <button type="button" aria-label={`Retirer la tentative ${i + 1}`} className="grid size-11 place-items-center rounded-full text-ink-soft hover:bg-sunken" onClick={() => setAttempts(attempts.filter(x => x.id !== a.id))}><X size={16} aria-hidden /></button>
                </div>
                <div className="grid gap-3 sm:grid-cols-2">
                  <Field label="Session">{id => <TextInput id={id} value={a.session} maxLength={80} onChange={e => setAttempt(a.id, { session: e.target.value })} placeholder="Session de mai" />}</Field>
                  <Field label="Date">{id => <TextInput id={id} type="date" value={a.date ?? ''} onChange={e => setAttempt(a.id, { date: e.target.value || null })} />}</Field>
                  <Field label="Résultat">{id => <Select id={id} value={a.outcome} onChange={e => setAttempt(a.id, { outcome: e.target.value as Attempt['outcome'] })}>{Object.entries(OUTCOME_LABEL).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</Select>}</Field>
                  <div className="grid grid-cols-2 gap-2">
                    <Field label="Note">{id => <TextInput id={id} type="number" inputMode="decimal" step="any" value={a.score ?? ''} onChange={e => setAttempt(a.id, { score: e.target.value === '' ? null : Number(e.target.value) })} />}</Field>
                    <Field label="Sur">{id => <TextInput id={id} type="number" inputMode="decimal" step="any" min={0} value={a.scoreMax ?? ''} onChange={e => setAttempt(a.id, { scoreMax: e.target.value === '' ? null : Math.max(0.01, Number(e.target.value)) })} />}</Field>
                  </div>
                </div>
              </div>
            ))}
            <Button size="sm" onClick={() => setAttempts([...attempts, { id: crypto.randomUUID(), session: '', date: dueDate || null, outcome: 'planned', score: null, scoreMax: null }])}>Ajouter une tentative</Button>
          </fieldset>
        )}
        {lastPassed && !doneAt && (
          <Banner tone="ok" action={<Button size="sm" variant="primary" onClick={() => setDoneAt(new Date().toISOString())}>Marquer comme validée</Button>}>
            Dernière tentative réussie. Veux-tu marquer cette étape comme validée ?
          </Banner>
        )}
        <label className="flex min-h-11 items-center gap-3 text-[15px]">
          <input type="checkbox" className="size-5 accent-[var(--lo-sage)]" checked={!!doneAt} onChange={e => setDoneAt(e.target.checked ? new Date().toISOString() : null)} />
          {kind === 'exam' ? 'Étape validée' : 'Étape faite'}
        </label>
        <button type="submit" hidden />
      </form>
    </Sheet>
  );
}
