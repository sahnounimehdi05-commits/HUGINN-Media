import { Plus, X } from 'lucide-react';
import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import { useData } from '../../app/data';
import { useAreas } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { DataError } from '../../data/errors';
import { addDays } from '../../domain/dates';
import { Button } from '../../ui/Button';
import { Sheet } from '../../ui/Dialog';
import { Choice, Field, Select, TextArea, TextInput } from '../../ui/Field';

type Check = { id: string; text: string; done: boolean };

/** Création ou modification d'une tâche. `defaults` préremplit (ex. date choisie dans le calendrier, étape d'un objectif). */
export function TaskForm({ open, onOpenChange, task, defaults }: { open: boolean; onOpenChange: (o: boolean) => void; task?: Row; defaults?: Partial<Record<string, unknown>> }) {
  const { repo } = useData();
  const today = useToday();
  const areas = useAreas();
  const init = { ...defaults, ...task } as Record<string, unknown>;
  const [title, setTitle] = useState(String(init.title ?? ''));
  const [notes, setNotes] = useState(String(init.notes ?? ''));
  const [priority, setPriority] = useState((init.priority as string) ?? 'normal');
  const [plannedDate, setPlannedDate] = useState(task ? String(init.plannedDate ?? '') : String(init.plannedDate ?? today.date));
  const [dueDate, setDueDate] = useState(String(init.dueDate ?? ''));
  const [hasBlock, setHasBlock] = useState(!!init.timeBlock);
  const tb = init.timeBlock as { start: string; durationMin: number } | null | undefined;
  const [blockStart, setBlockStart] = useState(tb?.start ?? '18:00');
  const [blockDur, setBlockDur] = useState(tb?.durationMin ?? 60);
  const [areaId, setAreaId] = useState(String(init.areaId ?? ''));
  const [goalId, setGoalId] = useState(String(init.goalId ?? ''));
  const [milestoneId, setMilestoneId] = useState(String(init.milestoneId ?? ''));
  const [checklist, setChecklist] = useState<Check[]>((init.checklist as Check[]) ?? []);
  const [newItem, setNewItem] = useState('');
  const [error, setError] = useState<string | null>(null);
  const goals = useLiveQuery(async () => (await repo.listActive('goals')).filter(g => g.status === 'active' || g.id === goalId), [repo, goalId]);
  const milestones = useLiveQuery(async () => (goalId ? (await repo.listActive('milestones')).filter(m => m.goalId === goalId).sort((a, b) => (a.order as number) - (b.order as number)) : []), [repo, goalId]);

  const save = async () => {
    setError(null);
    const data = {
      title: title.trim(), notes: notes.trim() || undefined, priority,
      plannedDate: plannedDate || null, dueDate: dueDate || null,
      timeBlock: hasBlock && plannedDate ? { start: blockStart, durationMin: blockDur } : null,
      areaId: areaId || null, goalId: goalId || null, milestoneId: goalId ? milestoneId || null : null, checklist,
    };
    try {
      if (task) await repo.update('tasks', task.id, data);
      else await repo.create('tasks', { ...data, status: 'todo', completedAt: null, order: Date.now() });
      onOpenChange(false);
    } catch (e) { setError(e instanceof DataError ? e.message : 'Enregistrement impossible.'); }
  };

  return (
    <Sheet open={open} onOpenChange={onOpenChange} title={task ? 'Modifier la tâche' : 'Nouvelle tâche'}
      footer={<><Button variant="quiet" onClick={() => onOpenChange(false)}>Annuler</Button><Button variant="primary" disabled={!title.trim()} onClick={save}>Enregistrer</Button></>}>
      <form className="space-y-6 pb-2" onSubmit={e => { e.preventDefault(); void save(); }}>
        <Field label="Tâche" error={error}>{(id, d) => <TextInput id={id} aria-describedby={d} value={title} maxLength={200} onChange={e => setTitle(e.target.value)} autoFocus />}</Field>
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Prévue le" hint={<span className="flex gap-3"><button type="button" className="underline underline-offset-2" onClick={() => setPlannedDate(today.date)}>Aujourd'hui</button><button type="button" className="underline underline-offset-2" onClick={() => setPlannedDate(addDays(today.date, 1))}>Demain</button><button type="button" className="underline underline-offset-2" onClick={() => { setPlannedDate(''); setHasBlock(false); }}>Sans date</button></span>}>
            {(id, d) => <TextInput id={id} aria-describedby={d} type="date" value={plannedDate} onChange={e => setPlannedDate(e.target.value)} />}
          </Field>
          <Field label="Échéance (facultatif)">{id => <TextInput id={id} type="date" value={dueDate} onChange={e => setDueDate(e.target.value)} />}</Field>
        </div>
        <Choice label="Priorité" value={priority} onChange={setPriority} options={[{ value: 'high', label: 'Haute' }, { value: 'normal', label: 'Normale' }, { value: 'low', label: 'Basse' }]} />
        <div className="space-y-3">
          <label className="flex min-h-11 items-center gap-3 text-[15px]">
            <input type="checkbox" className="size-5 accent-[var(--lo-sage)]" checked={hasBlock} disabled={!plannedDate} onChange={e => setHasBlock(e.target.checked)} />
            Réserver un créneau {!plannedDate && <span className="text-sm text-ink-soft">(choisis d'abord une date)</span>}
          </label>
          {hasBlock && plannedDate && (
            <div className="grid grid-cols-2 gap-4">
              <Field label="Début">{id => <TextInput id={id} type="time" value={blockStart} onChange={e => setBlockStart(e.target.value)} />}</Field>
              <Field label="Durée (min)">{id => <TextInput id={id} type="number" inputMode="numeric" min={5} max={1440} step={5} value={blockDur} onChange={e => setBlockDur(Math.max(5, Math.min(1440, Number(e.target.value) || 60)))} />}</Field>
            </div>
          )}
        </div>
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Domaine de vie">{id => <Select id={id} value={areaId} onChange={e => setAreaId(e.target.value)}><option value="">Aucun</option>{areas?.map(a => <option key={a.id} value={a.id}>{String(a.name)}</option>)}</Select>}</Field>
          <Field label="Objectif">{id => <Select id={id} value={goalId} onChange={e => { setGoalId(e.target.value); setMilestoneId(''); }}><option value="">Aucun</option>{goals?.map(g => <option key={g.id} value={g.id}>{String(g.title)}</option>)}</Select>}</Field>
          {goalId && (milestones?.length ?? 0) > 0 && (
            <Field label="Étape">{id => <Select id={id} value={milestoneId} onChange={e => setMilestoneId(e.target.value)}><option value="">Aucune</option>{milestones?.map(m => <option key={m.id} value={m.id}>{String(m.title)}</option>)}</Select>}</Field>
          )}
        </div>
        <fieldset>
          <legend className="mb-1.5 text-[15px] font-medium">Sous-tâches</legend>
          <ul className="space-y-1">
            {checklist.map(c => (
              <li key={c.id} className="flex min-h-11 items-center gap-3">
                <input type="checkbox" aria-label={c.text} className="size-5 accent-[var(--lo-sage)]" checked={c.done} onChange={() => setChecklist(checklist.map(x => x.id === c.id ? { ...x, done: !x.done } : x))} />
                <span className="flex-1">{c.text}</span>
                <button type="button" aria-label={`Retirer ${c.text}`} className="grid size-11 place-items-center rounded-full text-ink-soft hover:bg-sunken" onClick={() => setChecklist(checklist.filter(x => x.id !== c.id))}><X size={16} aria-hidden /></button>
              </li>
            ))}
          </ul>
          <div className="mt-2 flex gap-2">
            <TextInput aria-label="Nouvelle sous-tâche" placeholder="Ajouter une sous-tâche" value={newItem} maxLength={300} onChange={e => setNewItem(e.target.value)}
              onKeyDown={e => { if (e.key === 'Enter' && newItem.trim()) { e.preventDefault(); setChecklist([...checklist, { id: crypto.randomUUID(), text: newItem.trim(), done: false }]); setNewItem(''); } }} />
            <Button size="sm" aria-label="Ajouter la sous-tâche" disabled={!newItem.trim()} onClick={() => { setChecklist([...checklist, { id: crypto.randomUUID(), text: newItem.trim(), done: false }]); setNewItem(''); }}><Plus size={16} aria-hidden /></Button>
          </div>
        </fieldset>
        <Field label="Notes">{id => <TextArea id={id} value={notes} maxLength={5000} onChange={e => setNotes(e.target.value)} />}</Field>
        <button type="submit" hidden />
      </form>
    </Sheet>
  );
}
