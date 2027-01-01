import { useLiveQuery } from 'dexie-react-hooks';
import { useState, type FormEvent } from 'react';
import { useData } from '../../app/data';
import type { Row } from '../../data/db';
import { DataError } from '../../data/errors';
import { Button } from '../../ui/Button';
import { ConfirmDialog } from '../../ui/ConfirmDialog';
import { Field, Select, TextInput } from '../../ui/Field';
import { Section } from '../../ui/Layout';

export const COLORS: { value: string; label: string; swatch: string }[] = [
  { value: 'sage', label: 'Sauge', swatch: '#8FA382' }, { value: 'olive', label: 'Olive', swatch: '#9C9A6A' },
  { value: 'sand', label: 'Sable', swatch: '#CDB791' }, { value: 'clay', label: 'Argile', swatch: '#C08A76' },
  { value: 'lavender', label: 'Lavande', swatch: '#A39BB8' }, { value: 'mist', label: 'Brume', swatch: '#93A9AE' },
  { value: 'rose', label: 'Rose', swatch: '#C69A9E' }, { value: 'ochre', label: 'Ocre', swatch: '#C49A52' },
];
const swatch = (v: unknown) => COLORS.find(c => c.value === v)?.swatch ?? '#ccc';

/** Domaines de vie : les seules données utilisateur créables à l'étape 1. */
export function AreasSection() {
  const { repo } = useData();
  const areas = useLiveQuery(async () => (await repo.listActive('areas')).sort((a, b) => (a.order as number) - (b.order as number) || String(a.name).localeCompare(String(b.name), 'fr')), [repo]);
  const [name, setName] = useState('');
  const [color, setColor] = useState('sage');
  const [error, setError] = useState<string | null>(null);
  const [editing, setEditing] = useState<{ id: string; name: string } | null>(null);
  const [deleting, setDeleting] = useState<Row | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  const add = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    try {
      await repo.create('areas', { name: name.trim(), colorToken: color, icon: '', order: areas?.length ?? 0, archivedAt: null });
      setName('');
    } catch (err) { setError(err instanceof DataError ? err.message : 'Impossible d\'ajouter ce domaine.'); }
  };
  const rename = async () => {
    if (!editing) return;
    try { await repo.update('areas', editing.id, { name: editing.name.trim() }); setEditing(null); setError(null); }
    catch (err) { setError(err instanceof DataError ? err.message : 'Impossible de renommer.'); }
  };

  return (
    <Section title="Domaines de vie" id="domaines" description="Des grandes catégories pour ranger plus tard tes habitudes, objectifs et tâches (par exemple : Santé, Études — DCG, Finances).">
      {areas && areas.length > 0 && (
        <ul className="mb-6 divide-y divide-line border-y border-line" aria-label="Tes domaines">
          {areas.map(a => (
            <li key={a.id} className="flex min-h-14 flex-wrap items-center gap-3 py-2">
              <span aria-hidden className="size-3 shrink-0 rounded-full" style={{ background: swatch(a.colorToken) }} />
              {editing?.id === a.id ? (
                <form className="flex flex-1 flex-wrap gap-2" onSubmit={e => { e.preventDefault(); void rename(); }}>
                  <TextInput aria-label="Nouveau nom" className="min-w-40 flex-1" value={editing.name} maxLength={60} autoFocus onChange={e => setEditing({ ...editing, name: e.target.value })} />
                  <Button size="sm" type="submit">Enregistrer</Button>
                  <Button size="sm" variant="quiet" onClick={() => setEditing(null)}>Annuler</Button>
                </form>
              ) : (
                <>
                  <span className="flex-1 text-ink">{String(a.name)}</span>
                  <Button size="sm" variant="quiet" onClick={() => setEditing({ id: a.id, name: String(a.name) })}>Renommer</Button>
                  <Button size="sm" variant="quiet" onClick={() => setDeleting(a)}>Supprimer</Button>
                </>
              )}
            </li>
          ))}
        </ul>
      )}
      {areas && areas.length === 0 && <p className="mb-6 text-ink-soft">Aucun domaine pour l'instant.</p>}
      {notice && <p role="status" className="mb-4 text-sm text-sage-deep">{notice}</p>}
      <form onSubmit={add} className="grid gap-4 md:grid-cols-[1fr_180px_auto] md:items-end">
        <Field label="Nouveau domaine" error={error}>
          {(id, d) => <TextInput id={id} aria-describedby={d} value={name} maxLength={60} required onChange={e => setName(e.target.value)} placeholder="Santé" />}
        </Field>
        <Field label="Couleur">
          {id => <Select id={id} value={color} onChange={e => setColor(e.target.value)}>{COLORS.map(c => <option key={c.value} value={c.value}>{c.label}</option>)}</Select>}
        </Field>
        <Button type="submit" disabled={!name.trim()}>Ajouter</Button>
      </form>
      <ConfirmDialog
        open={!!deleting} onOpenChange={o => { if (!o) setDeleting(null); }}
        title="Mettre ce domaine à la corbeille ?"
        description={<>« {String(deleting?.name ?? '')} » ira dans la corbeille, d'où tu pourras le restaurer.</>}
        confirmLabel="Mettre à la corbeille"
        onConfirm={async () => { if (deleting) { await repo.softDelete('areas', deleting.id); setNotice(`« ${String(deleting.name)} » est dans la corbeille.`); } }}
      />
    </Section>
  );
}
