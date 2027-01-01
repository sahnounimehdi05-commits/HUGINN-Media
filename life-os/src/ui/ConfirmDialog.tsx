import { useState, type ReactNode } from 'react';
import { Button } from './Button';
import { Sheet } from './Dialog';

/**
 * Confirmation explicite avant toute action destructive (CONCEPTION.md §4.6).
 * `typeToConfirm` impose de taper un mot : utilisé pour les suppressions définitives (double confirmation).
 */
export function ConfirmDialog({ open, onOpenChange, title, description, confirmLabel, onConfirm, danger = false, typeToConfirm }: {
  open: boolean; onOpenChange: (o: boolean) => void; title: string; description: ReactNode; confirmLabel: string;
  onConfirm: () => void | Promise<void>; danger?: boolean; typeToConfirm?: string;
}) {
  const [typed, setTyped] = useState('');
  const [busy, setBusy] = useState(false);
  const ready = !typeToConfirm || typed.trim().toLocaleLowerCase('fr') === typeToConfirm.toLocaleLowerCase('fr');
  return (
    <Sheet
      open={open}
      onOpenChange={o => { if (!o) setTyped(''); onOpenChange(o); }}
      title={title}
      description={description}
      footer={<>
        <Button variant="quiet" onClick={() => onOpenChange(false)}>Annuler</Button>
        <Button variant={danger ? 'danger' : 'primary'} disabled={!ready || busy} onClick={async () => {
          setBusy(true);
          try { await onConfirm(); onOpenChange(false); setTyped(''); } finally { setBusy(false); }
        }}>{confirmLabel}</Button>
      </>}
    >
      {typeToConfirm && (
        <label className="block text-sm text-ink-soft">
          Pour confirmer, écris <strong className="text-ink">{typeToConfirm}</strong>
          <input className="mt-2 block w-full rounded-sm border border-line bg-bg px-3 py-2.5 text-ink" value={typed} onChange={e => setTyped(e.target.value)} autoComplete="off" />
        </label>
      )}
    </Sheet>
  );
}
