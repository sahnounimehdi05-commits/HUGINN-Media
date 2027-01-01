import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import { useData } from '../../app/data';
import { useAreas } from '../../app/queries';
import { useToday } from '../../app/today';
import type { Row } from '../../data/db';
import { DataError } from '../../data/errors';
import { wallTimeWarning } from '../../domain/calendar';
import { addDays } from '../../domain/dates';
import { deviceTimeZone, isValidTimeZone } from '../../domain/timezones';
import { Button } from '../../ui/Button';
import { ConfirmDialog } from '../../ui/ConfirmDialog';
import { Sheet } from '../../ui/Dialog';
import { Field, Select, TextArea, TextInput } from '../../ui/Field';
import { Banner } from '../../ui/Layout';

/** Événement (repère d'agenda en heure murale + fuseau, §6.4). */
export function EventForm({ open, onOpenChange, event, defaults }: { open: boolean; onOpenChange: (o: boolean) => void; event?: Row; defaults?: Partial<Record<string, unknown>> }) {
  const { repo } = useData();
  const today = useToday();
  const areas = useAreas();
  const init = { ...defaults, ...event } as Record<string, unknown>;
  const [title, setTitle] = useState(String(init.title ?? ''));
  const [allDay, setAllDay] = useState(!!init.allDay);
  const [date, setDate] = useState(String(init.date ?? today.date));
  const [start, setStart] = useState(String(init.start ?? '09:00'));
  const [end, setEnd] = useState(String(init.end ?? ''));
  const [endDate, setEndDate] = useState(String(init.endDate ?? ''));
  const [timeZone, setTimeZone] = useState(String(init.timeZone ?? deviceTimeZone()));
  const [location, setLocation] = useState(String(init.location ?? ''));
  const [notes, setNotes] = useState(String(init.notes ?? ''));
  const [areaId, setAreaId] = useState(String(init.areaId ?? ''));
  const [goalId, setGoalId] = useState(String(init.goalId ?? ''));
  const [milestoneId, setMilestoneId] = useState(String(init.milestoneId ?? ''));
  const [error, setError] = useState<string | null>(null);
  const [deleting, setDeleting] = useState(false);
  const goals = useLiveQuery(async () => (await repo.listActive('goals')).filter(g => g.status === 'active' || g.id === goalId), [repo, goalId]);
  const milestones = useLiveQuery(async () => (goalId ? (await repo.listActive('milestones')).filter(m => m.goalId === goalId) : []), [repo, goalId]);
  const tzOk = isValidTimeZone(timeZone);
  const sameDay = !endDate || endDate === date;
  const endBeforeStart = !allDay && !!end && sameDay && end <= start;
  const warnings = tzOk && !allDay ? [wallTimeWarning(date, start, timeZone), end ? wallTimeWarning(endDate || date, end, timeZone) : null].filter(Boolean) : [];

  const save = async () => {
    setError(null);
    if (!tzOk) { setError('Fuseau horaire inconnu.'); return; }
    const data = {
      title: title.trim(), allDay, date, start: allDay ? null : start, end: allDay ? null : end || null, endDate: endDate && endDate !== date ? endDate : null,
      timeZone, location: location.trim() || undefined, notes: notes.trim() || undefined,
      areaId: areaId || null, goalId: goalId || null, milestoneId: goalId ? milestoneId || null : null, recurrence: null,
    };
    try {
      if (event) await repo.update('events', event.id, data);
      else await repo.create('events', data);
      onOpenChange(false);
    } catch (e) { setError(e instanceof DataError ? e.message : 'Enregistrement impossible.'); }
  };

  return (
    <Sheet open={open} onOpenChange={onOpenChange} title={event ? 'Modifier l\'événement' : 'Nouvel événement'}
      footer={<>
        {event && <Button variant="danger" className="mr-auto" onClick={() => setDeleting(true)}>Supprimer</Button>}
        <Button variant="quiet" onClick={() => onOpenChange(false)}>Annuler</Button>
        <Button variant="primary" disabled={!title.trim() || endBeforeStart} onClick={save}>Enregistrer</Button>
      </>}>
      <form className="space-y-6 pb-2" onSubmit={e => { e.preventDefault(); void save(); }}>
        <Field label="Événement" error={error}>{(id, d) => <TextInput id={id} aria-describedby={d} value={title} maxLength={200} onChange={e => setTitle(e.target.value)} autoFocus />}</Field>
        <label className="flex min-h-11 items-center gap-3 text-[15px]"><input type="checkbox" className="size-5 accent-[var(--lo-sage)]" checked={allDay} onChange={e => setAllDay(e.target.checked)} />Toute la journée</label>
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Date">{id => <TextInput id={id} type="date" value={date} onChange={e => setDate(e.target.value)} />}</Field>
          <Field label="Jusqu'au (facultatif)">{id => <TextInput id={id} type="date" min={date} value={endDate} onChange={e => setEndDate(e.target.value)} />}</Field>
          {!allDay && <>
            <Field label="Début">{id => <TextInput id={id} type="time" value={start} onChange={e => setStart(e.target.value)} />}</Field>
            <Field label="Fin (facultatif)">{id => <TextInput id={id} type="time" value={end} onChange={e => setEnd(e.target.value)} />}</Field>
          </>}
        </div>
        {endBeforeStart && (
          <Banner tone="warn" action={<Button size="sm" onClick={() => setEndDate(addDays(date, 1))}>Oui, le lendemain</Button>}>La fin est avant le début. Se termine-t-il le lendemain ?</Banner>
        )}
        {warnings.map(w => <Banner key={w} tone="warn">{w}</Banner>)}
        <Field label="Fuseau horaire" hint={timeZone !== deviceTimeZone() ? `Différent de celui de l'appareil (${deviceTimeZone()}).` : 'Celui de l\'appareil.'} error={tzOk ? null : 'Fuseau inconnu (exemple : Europe/Paris).'}>
          {(id, d) => <TextInput id={id} aria-describedby={d} value={timeZone} onChange={e => setTimeZone(e.target.value.trim())} list="lo-timezones" />}
        </Field>
        <datalist id="lo-timezones">{['Europe/Paris', 'Europe/London', 'Europe/Brussels', 'Africa/Casablanca', 'Africa/Algiers', 'Africa/Tunis', 'America/New_York', 'America/Montreal', 'Asia/Tokyo', 'Pacific/Auckland', 'UTC'].map(z => <option key={z} value={z} />)}</datalist>
        <Field label="Lieu (facultatif)">{id => <TextInput id={id} value={location} maxLength={200} onChange={e => setLocation(e.target.value)} />}</Field>
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Domaine de vie">{id => <Select id={id} value={areaId} onChange={e => setAreaId(e.target.value)}><option value="">Aucun</option>{areas?.map(a => <option key={a.id} value={a.id}>{String(a.name)}</option>)}</Select>}</Field>
          <Field label="Objectif">{id => <Select id={id} value={goalId} onChange={e => { setGoalId(e.target.value); setMilestoneId(''); }}><option value="">Aucun</option>{goals?.map(g => <option key={g.id} value={g.id}>{String(g.title)}</option>)}</Select>}</Field>
          {goalId && (milestones?.length ?? 0) > 0 && <Field label="Étape">{id => <Select id={id} value={milestoneId} onChange={e => setMilestoneId(e.target.value)}><option value="">Aucune</option>{milestones?.map(m => <option key={m.id} value={m.id}>{String(m.title)}</option>)}</Select>}</Field>}
        </div>
        <Field label="Notes">{id => <TextArea id={id} value={notes} maxLength={5000} onChange={e => setNotes(e.target.value)} />}</Field>
        <button type="submit" hidden />
      </form>
      {event && <ConfirmDialog open={deleting} onOpenChange={setDeleting} title="Mettre cet événement à la corbeille ?" description="Tu pourras le restaurer depuis la corbeille." confirmLabel="Mettre à la corbeille"
        onConfirm={async () => { await repo.softDelete('events', event.id); onOpenChange(false); }} />}
    </Sheet>
  );
}
