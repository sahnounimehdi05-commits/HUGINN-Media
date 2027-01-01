import { useState } from 'react';
import { useData } from '../../app/data';
import { useAreas } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { DataError } from '../../data/errors';
import { Button } from '../../ui/Button';
import { Sheet } from '../../ui/Dialog';
import { Choice, Field, Select, TextArea, TextInput } from '../../ui/Field';

type Metric = { unit: string; baseline: number; target: number; source: 'checkins' | 'weight'; decimals: number };

/**
 * Création / modification d'un objectif. Tout changement de point de départ, de cible, d'unité ou de mode
 * est tracé dans une révision (§4.4). Changer l'unité est refusé s'il existe des mesures.
 */
export function GoalForm({ open, onOpenChange, goal, hasCheckins }: { open: boolean; onOpenChange: (o: boolean) => void; goal?: Row; hasCheckins?: boolean }) {
  const { repo } = useData();
  const today = useToday();
  const areas = useAreas();
  const m0 = goal?.metric as Metric | null | undefined;
  const [title, setTitle] = useState(String(goal?.title ?? ''));
  const [why, setWhy] = useState(String(goal?.why ?? ''));
  const [horizon, setHorizon] = useState(String(goal?.horizon ?? 'medium'));
  const [areaId, setAreaId] = useState(String(goal?.areaId ?? ''));
  const [startDate, setStartDate] = useState(String(goal?.startDate ?? today.date));
  const [targetDate, setTargetDate] = useState(String(goal?.targetDate ?? ''));
  const [mode, setMode] = useState(String(goal?.progressMode ?? 'milestones'));
  const [metric, setMetric] = useState<Metric>(m0 ?? { unit: 'kg', baseline: 0, target: 10, source: 'checkins', decimals: 1 });
  const [reason, setReason] = useState('');
  const [error, setError] = useState<string | null>(null);
  const unitLocked = !!goal && !!hasCheckins && m0?.source === 'checkins';
  const changes: { field: 'baseline' | 'target' | 'unit' | 'progressMode'; from: string | number; to: string | number }[] = [];
  if (goal) {
    if (goal.progressMode !== mode) changes.push({ field: 'progressMode', from: String(goal.progressMode), to: mode });
    if (m0 && mode === 'metric') {
      if (m0.baseline !== metric.baseline) changes.push({ field: 'baseline', from: m0.baseline, to: metric.baseline });
      if (m0.target !== metric.target) changes.push({ field: 'target', from: m0.target, to: metric.target });
      if (m0.unit !== metric.unit) changes.push({ field: 'unit', from: m0.unit, to: metric.unit });
    }
  }

  const save = async () => {
    setError(null);
    if (mode === 'metric' && metric.baseline === metric.target) { setError('Le point de départ et la cible doivent être différents.'); return; }
    if (unitLocked && m0 && m0.unit !== metric.unit) { setError('L\'unité ne peut pas changer tant qu\'il existe des mesures (pas de conversion automatique).'); return; }
    const data = {
      title: title.trim(), why: why.trim() || undefined, horizon, areaId: areaId || null, startDate, targetDate: targetDate || null,
      progressMode: mode, metric: mode === 'metric' ? { ...metric, unit: metric.unit.trim() } : null,
    };
    try {
      if (goal) {
        await repo.update('goals', goal.id, data);
        for (const c of changes) await repo.create('goalRevisions', { goalId: goal.id, date: today.date, ...c, reason: reason.trim() || undefined });
      } else {
        await repo.create('goals', { ...data, status: 'active', closedAt: null });
      }
      onOpenChange(false);
    } catch (e) { setError(e instanceof DataError ? e.message : 'Enregistrement impossible.'); }
  };
  const numInput = (label: string, key: 'baseline' | 'target') => (
    <Field label={label}>{id => <TextInput id={id} type="number" inputMode="decimal" step="any" value={metric[key]} onChange={e => setMetric({ ...metric, [key]: Number(e.target.value) })} />}</Field>
  );

  return (
    <Sheet open={open} onOpenChange={onOpenChange} title={goal ? 'Modifier l\'objectif' : 'Nouvel objectif'}
      footer={<><Button variant="quiet" onClick={() => onOpenChange(false)}>Annuler</Button><Button variant="primary" disabled={!title.trim()} onClick={save}>Enregistrer</Button></>}>
      <form className="space-y-6 pb-2" onSubmit={e => { e.preventDefault(); void save(); }}>
        <Field label="Objectif" error={error}>{(id, d) => <TextInput id={id} aria-describedby={d} value={title} maxLength={200} onChange={e => setTitle(e.target.value)} placeholder="Obtenir le DCG" autoFocus />}</Field>
        <Field label="Pourquoi c'est important (facultatif)">{id => <TextArea id={id} value={why} maxLength={2000} onChange={e => setWhy(e.target.value)} />}</Field>
        <Choice label="Horizon" value={horizon} onChange={setHorizon} options={[{ value: 'short', label: 'Court' }, { value: 'medium', label: 'Moyen' }, { value: 'long', label: 'Long' }]} />
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Début">{id => <TextInput id={id} type="date" value={startDate} onChange={e => setStartDate(e.target.value)} />}</Field>
          <Field label="Échéance (facultatif)">{id => <TextInput id={id} type="date" value={targetDate} onChange={e => setTargetDate(e.target.value)} />}</Field>
        </div>
        <Field label="Domaine de vie">{id => <Select id={id} value={areaId} onChange={e => setAreaId(e.target.value)}><option value="">Aucun</option>{areas?.map(a => <option key={a.id} value={a.id}>{String(a.name)}</option>)}</Select>}</Field>
        <Choice label="Suivi de la progression" value={mode} onChange={setMode}
          options={[{ value: 'milestones', label: 'Par étapes' }, { value: 'metric', label: 'Par une mesure' }, { value: 'manual', label: 'Estimation en %' }]} />
        {mode === 'metric' && (
          <div className="space-y-4 rounded-md border border-line p-4">
            <Choice label="Source des mesures" value={metric.source} onChange={s => setMetric({ ...metric, source: s, unit: s === 'weight' ? 'kg' : metric.unit })}
              options={[{ value: 'checkins', label: 'Saisies dans l\'objectif' }, { value: 'weight', label: 'Mon poids (Santé)' }]} />
            <div className="grid grid-cols-2 gap-4">
              {numInput('Point de départ', 'baseline')}
              {numInput('Cible', 'target')}
              <Field label="Unité" hint={unitLocked ? 'Verrouillée : des mesures existent.' : undefined}>{(id, d) => <TextInput id={id} aria-describedby={d} value={metric.unit} maxLength={20} disabled={unitLocked || metric.source === 'weight'} onChange={e => setMetric({ ...metric, unit: e.target.value })} />}</Field>
              <Field label="Décimales">{id => <Select id={id} value={metric.decimals} onChange={e => setMetric({ ...metric, decimals: Number(e.target.value) })}>{[0, 1, 2].map(n => <option key={n} value={n}>{n}</option>)}</Select>}</Field>
            </div>
          </div>
        )}
        {changes.length > 0 && (
          <Field label="Raison du changement (facultatif)" hint="Gardée dans l'historique de l'objectif. Les mesures ne sont pas modifiées.">
            {(id, d) => <TextInput id={id} aria-describedby={d} value={reason} maxLength={500} onChange={e => setReason(e.target.value)} />}
          </Field>
        )}
        <button type="submit" hidden />
      </form>
    </Sheet>
  );
}
