import type { InputHTMLAttributes, ReactNode, SelectHTMLAttributes } from 'react';
import { useId } from 'react';
import { cx } from './cx';

const control = 'block w-full min-h-11 rounded-sm border border-line bg-surface px-3 py-2 text-ink placeholder:text-ink-soft/80 focus:border-sage';

export function Field({ label, hint, error, children }: { label: string; hint?: ReactNode; error?: string | null; children: (id: string, describedBy?: string) => ReactNode }) {
  const id = useId();
  const hintId = hint || error ? `${id}-hint` : undefined;
  return (
    <div className="space-y-1.5">
      <label htmlFor={id} className="block text-[15px] font-medium text-ink">{label}</label>
      {children(id, hintId)}
      {(hint || error) && <p id={hintId} className={cx('text-sm', error ? 'text-clay' : 'text-ink-soft')}>{error ?? hint}</p>}
    </div>
  );
}
export const TextInput = ({ className, ...p }: InputHTMLAttributes<HTMLInputElement>) => <input className={cx(control, className)} {...p} />;
export const Select = ({ className, ...p }: SelectHTMLAttributes<HTMLSelectElement>) => <select className={cx(control, 'pr-8', className)} {...p} />;
