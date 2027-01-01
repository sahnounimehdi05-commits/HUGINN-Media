import * as RD from '@radix-ui/react-dialog';
import { X } from 'lucide-react';
import type { ReactNode } from 'react';
import { cx } from './cx';

/**
 * Feuille modale : monte du bas sur mobile, centrée sur ordinateur (CONCEPTION.md §9.5).
 * Accessibilité (focus, Échap, lecteurs d'écran) assurée par Radix.
 */
export function Sheet({ open, onOpenChange, title, description, children, footer, dismissible = true }: {
  open: boolean; onOpenChange: (o: boolean) => void; title: string; description?: ReactNode; children?: ReactNode; footer?: ReactNode; dismissible?: boolean;
}) {
  return (
    <RD.Root open={open} onOpenChange={o => (dismissible || o ? onOpenChange(o) : undefined)}>
      <RD.Portal>
        <RD.Overlay className="fixed inset-0 z-40 bg-ink/25 data-[state=open]:animate-[fade_160ms_ease-out]" />
        <RD.Content
          onEscapeKeyDown={e => { if (!dismissible) e.preventDefault(); }}
          onPointerDownOutside={e => { if (!dismissible) e.preventDefault(); }}
          className={cx(
            'fixed z-50 bg-surface text-ink shadow-float border border-line flex flex-col',
            'inset-x-0 bottom-0 max-h-[88dvh] rounded-t-lg pb-[max(1rem,env(safe-area-inset-bottom))]',
            'md:inset-auto md:left-1/2 md:top-1/2 md:-translate-x-1/2 md:-translate-y-1/2 md:w-[min(560px,92vw)] md:rounded-lg md:pb-4',
            'data-[state=open]:animate-[rise_220ms_cubic-bezier(0.22,1,0.36,1)]',
          )}
        >
          <div className="flex items-start gap-4 px-6 pt-6">
            <div className="flex-1">
              <RD.Title className="font-serif text-2xl leading-tight">{title}</RD.Title>
              {description ? <RD.Description className="mt-2 text-ink-soft">{description}</RD.Description> : <RD.Description className="sr-only">{title}</RD.Description>}
            </div>
            {dismissible && (
              <RD.Close className="-mr-2 grid size-11 place-items-center rounded-full text-ink-soft hover:bg-sunken" aria-label="Fermer">
                <X size={20} />
              </RD.Close>
            )}
          </div>
          {children && <div className="overflow-y-auto px-6 pt-4">{children}</div>}
          {footer && <div className="flex flex-wrap justify-end gap-3 px-6 pt-6">{footer}</div>}
        </RD.Content>
      </RD.Portal>
    </RD.Root>
  );
}
