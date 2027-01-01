import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import { useData } from '../../app/data';
import { TABLES, TABLE_NAMES, type TableName } from '../../domain/registry';
import type { Row } from '../../data/db';
import { Button } from '../../ui/Button';
import { ConfirmDialog } from '../../ui/ConfirmDialog';
import { Banner, PageHeader } from '../../ui/Layout';
import { formatInstant, plural } from '../../ui/format';

const describe = (r: Row) => String(r.title ?? r.name ?? r.date ?? r.weekStart ?? '');

/** Corbeille : restauration groupée par opération, suppression définitive avec double confirmation (§4.6). */
export function TrashPage() {
  const { repo, db } = useData();
  const items = useLiveQuery(async () => {
    const list = await repo.listTrash();
    const counts = new Map<string, number>();
    for (const t of TABLE_NAMES) for (const r of await db.rows(t).toArray()) if (r.deletionId) counts.set(r.deletionId, (counts.get(r.deletionId) ?? 0) + 1);
    return list.map(it => ({ ...it, group: counts.get(it.row.deletionId!) ?? 1 }));
  }, [repo, db]);
  const [purging, setPurging] = useState<{ table: TableName; row: Row } | null>(null);
  const [emptying, setEmptying] = useState(false);
  const [message, setMessage] = useState<{ tone: 'ok' | 'warn'; text: string } | null>(null);

  const restore = async (row: Row) => {
    try { const n = await repo.restore(row.deletionId!); setMessage({ tone: 'ok', text: `${plural(n, 'élément restauré', 'éléments restaurés')}.` }); }
    catch (e) { setMessage({ tone: 'warn', text: (e as Error).message }); }
  };

  return (
    <>
      <PageHeader title="Corbeille">Ce que tu supprimes arrive ici. Rien n'est effacé sans ta confirmation.</PageHeader>
      {message && <div className="mb-6"><Banner tone={message.tone}>{message.text}</Banner></div>}
      {!items ? null : items.length === 0 ? (
        <p className="rounded-lg border border-dashed border-line px-6 py-10 text-center text-ink-soft">La corbeille est vide.</p>
      ) : (
        <>
          <ul className="divide-y divide-line border-y border-line" aria-label="Éléments supprimés">
            {items.map(({ table, row, group }) => (
              <li key={row.id} className="flex flex-wrap items-center gap-x-4 gap-y-2 py-4">
                <div className="min-w-0 flex-1">
                  <p className="text-[13px] uppercase tracking-[0.06em] text-ink-soft">{TABLES[table].label}</p>
                  <p className="truncate text-ink">{describe(row) || 'Sans titre'}</p>
                  <p className="text-sm text-ink-soft">Supprimé le {formatInstant(row.deletedAt)}{group > 1 ? ` · avec ${plural(group - 1, 'élément lié', 'éléments liés')}` : ''}</p>
                </div>
                <div className="flex flex-wrap gap-2">
                  <Button size="sm" onClick={() => restore(row)}>Restaurer</Button>
                  <Button size="sm" variant="danger" onClick={() => setPurging({ table, row })}>Supprimer définitivement</Button>
                </div>
              </li>
            ))}
          </ul>
          <div className="mt-8"><Button variant="danger" onClick={() => setEmptying(true)}>Vider la corbeille</Button></div>
        </>
      )}
      <ConfirmDialog
        open={!!purging} onOpenChange={o => { if (!o) setPurging(null); }} danger typeToConfirm="supprimer"
        title="Supprimer définitivement ?"
        description={<>« {purging ? describe(purging.row) || 'Sans titre' : ''} » et ses éléments liés seront effacés de cet appareil. C'est irréversible, sauf si tu as une sauvegarde.</>}
        confirmLabel="Supprimer définitivement"
        onConfirm={async () => { if (purging) { await repo.purge(purging.table, purging.row.id); setMessage({ tone: 'ok', text: 'Supprimé définitivement.' }); } }}
      />
      <ConfirmDialog
        open={emptying} onOpenChange={setEmptying} danger typeToConfirm="vider"
        title="Vider la corbeille ?"
        description={<>{plural(items?.length ?? 0, 'élément sera effacé', 'éléments seront effacés')} définitivement, avec leurs éléments liés. C'est irréversible.</>}
        confirmLabel="Vider la corbeille"
        onConfirm={async () => { const n = await repo.emptyTrash(); setMessage({ tone: 'ok', text: `Corbeille vidée (${plural(n, 'élément', 'éléments')}).` }); }}
      />
    </>
  );
}
