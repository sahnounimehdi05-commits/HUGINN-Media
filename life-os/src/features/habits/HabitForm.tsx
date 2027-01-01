import { useState } from 'react';
import { useData } from '../../app/data';
import { useAreas } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { DataError } from '../../data/errors';
import type { Frequency, HabitTarget } from '../../domain/habits';
import { withScheduleChange } from '../../domain/habits';
import { Button } from '../../ui/Button';
import { Sheet } from '../../ui/Dialog';
import { Choice, Field, MultiChoice, Select, TextArea, TextInput } from '../../ui/Field';
import { COLORS, ICONS } from '../../ui/icons';
import { cx } from '../../ui/cx';

const DAYS = [{ value: 1, label: 'L', title: 'lundi' }, { value: 2, label: 'M', title: 'mardi' }, { value: 3, label: 'M', title: 'mercredi' }, { value: 4, label: 'J', title: 'jeudi' }, { value: 5, label: 'V', title: 'vendredi' }, { value: 6, label: 'S', title: 'samedi' }, { value: 7, label: 'D', title: 'dimanche' }];

export function FrequencyEditor({ value, onChange }: { value: Frequency; onChange: (f: Frequency) => void }) {
  return (
    <div className="space-y-4">
      <Choice label="Fréquence" value={value.type} onChange={t => onChange(t === 'daily' ? { type: 'daily' } : t === 'weekdays' ? { type: 'weekdays', days: [1, 2, 3, 4, 5] } : t === 'perWeek' ? { type: 'perWeek', count: 3 } : { type: 'perMonth', count: 10 })}
        options={[{ value: 'daily', label: 'Tous les jours' }, { value: 'weekdays', label: 'Certains jours' }, { value: 'perWeek', label: 'X par semaine' }, { value: 'perMonth', label: 'X par mois' }]} />
      {value.type === 'weekdays' && <MultiChoice label="Jours" values={value.days} options={DAYS} onChange={days => days.length && onChange({ type: 'weekdays', days: days.sort() })} />}
      {(value.type === 'perWeek' || value.type === 'perMonth') && (
        <Field label={value.type === 'perWeek' ? 'Combien de fois par semaine' : 'Combien de fois par mois'}>
          {id => <TextInput id={id} type="number" inputMode="numeric" min={1} max={value.type === 'perWeek' ? 7 : 31} value={value.count}
            onChange={e => onChange({ ...value, count: Math.max(1, Math.min(value.type === 'perWeek' ? 7 : 31, Number(e.target.value) || 1)) })} className="max-w-32" />}
        </Field>
      )}
    </div>
  );
}

/** Création ou modification d'une habitude. Changer la fréquence d'une habitude existante crée une version datée (§4.8). */
export function HabitForm({ open, onOpenChange, habit }: { open: boolean; onOpenChange: (o: boolean) => void; habit?: Row }) {
  const { repo } = useData();
  const today = useToday();
  const areas = useAreas();
  const current = habit ? ((habit.schedule as { from: string; frequency: Frequency }[]).at(-1)!.frequency) : ({ type: 'daily' } as Frequency);
  const [title, setTitle] = useState(String(habit?.title ?? ''));
  const [description, setDescription] = useState(String(habit?.description ?? ''));
  const [areaId, setAreaId] = useState<string>(String(habit?.areaId ?? ''));
  const [icon, setIcon] = useState(String(habit?.icon ?? 'sprout'));
  const [color, setColor] = useState(String(habit?.colorToken ?? 'sage'));
  const [target, setTarget] = useState<HabitTarget>((habit?.target as HabitTarget) ?? { kind: 'check' });
  const [freq, setFreq] = useState<Frequency>(current);
  const [from, setFrom] = useState(today.date);
  const [startDate, setStartDate] = useState(String(habit?.startDate ?? today.date));
  const [error, setError] = useState<string | null>(null);
  const freqChanged = !!habit && JSON.stringify(freq) !== JSON.stringify(current);

  const save = async () => {
    setError(null);
    const base = { title: title.trim(), description: description.trim() || undefined, areaId: areaId || null, icon, colorToken: color, target };
    try {
      if (habit) {
        const schedule = freqChanged ? withScheduleChange(habit.schedule as never, from < String(habit.startDate) ? String(habit.startDate) : from, freq) : habit.schedule;
        await repo.update('habits', habit.id, { ...base, schedule });
      } else {
        const count = (await repo.listActive('habits')).length;
        await repo.create('habits', { ...base, goalId: null, order: count, schedule: [{ from: startDate, frequency: freq }], startDate, archivedAt: null });
      }
      onOpenChange(false);
    } catch (e) { setError(e instanceof DataError ? e.message : 'Enregistrement impossible.'); }
  };

  return (
    <Sheet open={open} onOpenChange={onOpenChange} title={habit ? 'Modifier l\'habitude' : 'Nouvelle habitude'}
      footer={<><Button variant="quiet" onClick={() => onOpenChange(false)}>Annuler</Button><Button variant="primary" disabled={!title.trim()} onClick={save}>Enregistrer</Button></>}>
      <form className="space-y-6 pb-2" onSubmit={e => { e.preventDefault(); void save(); }}>
        <Field label="Nom" error={error}>{(id, d) => <TextInput id={id} aria-describedby={d} value={title} maxLength={200} onChange={e => setTitle(e.target.value)} placeholder="Marcher 20 minutes" autoFocus />}</Field>
        <FrequencyEditor value={freq} onChange={setFreq} />
        {freqChanged && (
          <Field label="Nouvelle fréquence à partir du" hint="Les jours d'avant gardent l'ancienne règle.">
            {(id, d) => <TextInput id={id} aria-describedby={d} type="date" value={from} onChange={e => setFrom(e.target.value)} className="max-w-52" />}
          </Field>
        )}
        <Choice label="Objectif du jour" value={target.kind} onChange={k => setTarget(k === 'check' ? { kind: 'check' } : { kind: 'quantity', amount: 8, unit: 'verres' })}
          options={[{ value: 'check', label: 'Fait / pas fait' }, { value: 'quantity', label: 'Une quantité' }]} />
        {target.kind === 'quantity' && (
          <div className="grid grid-cols-2 gap-4">
            <Field label="Quantité">{id => <TextInput id={id} type="number" inputMode="decimal" min={0.1} step="any" value={target.amount} onChange={e => setTarget({ ...target, amount: Math.max(0.1, Number(e.target.value) || 1) })} />}</Field>
            <Field label="Unité">{id => <TextInput id={id} value={target.unit} maxLength={20} onChange={e => setTarget({ ...target, unit: e.target.value })} />}</Field>
          </div>
        )}
        {!habit && <Field label="Commence le">{id => <TextInput id={id} type="date" value={startDate} onChange={e => setStartDate(e.target.value)} className="max-w-52" />}</Field>}
        <fieldset>
          <legend className="mb-1.5 text-[15px] font-medium">Icône</legend>
          <div className="flex flex-wrap gap-1.5">
            {Object.entries(ICONS).map(([k, { icon: I, label }]) => (
              <label key={k} title={label} className={cx('grid size-11 cursor-pointer place-items-center rounded-full border has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-sage', icon === k ? 'border-sage bg-sage-soft text-sage-deep' : 'border-transparent text-ink-soft hover:bg-sunken')}>
                <input type="radio" className="sr-only" aria-label={label} checked={icon === k} onChange={() => setIcon(k)} /><I size={20} strokeWidth={1.6} aria-hidden />
              </label>
            ))}
          </div>
        </fieldset>
        <div className="grid gap-4 md:grid-cols-2">
          <Field label="Couleur">{id => <Select id={id} value={color} onChange={e => setColor(e.target.value)}>{COLORS.map(c => <option key={c.value} value={c.value}>{c.label}</option>)}</Select>}</Field>
          <Field label="Domaine de vie">{id => <Select id={id} value={areaId} onChange={e => setAreaId(e.target.value)}><option value="">Aucun</option>{areas?.map(a => <option key={a.id} value={a.id}>{String(a.name)}</option>)}</Select>}</Field>
        </div>
        <Field label="Note (facultatif)">{id => <TextArea id={id} value={description} maxLength={2000} onChange={e => setDescription(e.target.value)} />}</Field>
        <button type="submit" hidden />
      </form>
    </Sheet>
  );
}
