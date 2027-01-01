import type { ReactNode } from 'react';
import { cx } from './cx';

/** En-tête de page : petite ligne en capitales + titre serif. */
export function PageHeader({ eyebrow, title, children }: { eyebrow?: string; title: string; children?: ReactNode }) {
  return (
    <header className="mb-10">
      {eyebrow && <p className="text-[13px] uppercase tracking-[0.08em] text-ink-soft">{eyebrow}</p>}
      <h1 className="mt-1 text-[32px] md:text-[40px]">{title}</h1>
      {children && <div className="mt-3 text-ink-soft">{children}</div>}
    </header>
  );
}

/** Section séparée par l'espace et un filet fin, pas par une carte (§9.5). */
export function Section({ title, description, children, className, id }: { title: string; description?: ReactNode; children: ReactNode; className?: string; id?: string }) {
  return (
    <section id={id} aria-labelledby={id ? `${id}-t` : undefined} className={cx('border-t border-line pt-8 pb-10', className)}>
      <h2 id={id ? `${id}-t` : undefined} className="text-[22px]">{title}</h2>
      {description && <div className="mt-2 max-w-[62ch] text-ink-soft">{description}</div>}
      <div className="mt-6">{children}</div>
    </section>
  );
}

export function Banner({ tone = 'info', children, action }: { tone?: 'info' | 'warn' | 'ok'; children: ReactNode; action?: ReactNode }) {
  return (
    <div role="status" className={cx(
      'flex flex-wrap items-center gap-x-4 gap-y-2 rounded-md border px-4 py-3 text-[15px]',
      tone === 'warn' && 'border-honey/40 bg-honey/8',
      tone === 'ok' && 'border-sage/30 bg-sage-soft/60',
      tone === 'info' && 'border-line bg-surface',
    )}>
      <div className="min-w-0 flex-1">{children}</div>
      {action}
    </div>
  );
}

export function Meta({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="flex flex-wrap justify-between gap-x-6 gap-y-1 border-b border-line py-3 last:border-0">
      <dt className="text-ink-soft">{label}</dt>
      <dd className="text-ink tabular">{children}</dd>
    </div>
  );
}
