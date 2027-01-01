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

export const TextArea = ({ className, ...p }: import('react').TextareaHTMLAttributes<HTMLTextAreaElement>) =>
  <textarea className={cx('block w-full min-h-24 rounded-sm border border-line bg-surface px-3 py-2 text-ink placeholder:text-ink-soft/80 focus:border-sage', className)} {...p} />;

/** Choix exclusif en pastilles (groupe radio accessible). */
export function Choice<T extends string | number>({ label, value, options, onChange }: { label: string; value: T; options: { value: T; label: string }[]; onChange: (v: T) => void }) {
  return (
    <fieldset>
      <legend className="mb-1.5 text-[15px] font-medium text-ink">{label}</legend>
      <div className="flex flex-wrap gap-2">
        {options.map(o => (
          <label key={String(o.value)} className={cx(
            'inline-flex min-h-11 cursor-pointer items-center rounded-full border px-4 text-[15px] transition-colors has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-sage',
            value === o.value ? 'border-sage bg-sage-soft text-sage-deep' : 'border-line text-ink hover:bg-sunken',
          )}>
            <input type="radio" className="sr-only" checked={value === o.value} onChange={() => onChange(o.value)} />
            {o.label}
          </label>
        ))}
      </div>
    </fieldset>
  );
}

/** Cases à cocher en pastilles (ex. jours de la semaine). */
export function MultiChoice<T extends string | number>({ label, values, options, onChange }: { label: string; values: T[]; options: { value: T; label: string; title?: string }[]; onChange: (v: T[]) => void }) {
  return (
    <fieldset>
      <legend className="mb-1.5 text-[15px] font-medium text-ink">{label}</legend>
      <div className="flex flex-wrap gap-2">
        {options.map(o => {
          const on = values.includes(o.value);
          return (
            <label key={String(o.value)} title={o.title} className={cx(
              'inline-flex size-11 cursor-pointer items-center justify-center rounded-full border text-[15px] has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-sage',
              on ? 'border-sage bg-sage-soft text-sage-deep' : 'border-line text-ink hover:bg-sunken',
            )}>
              <input type="checkbox" className="sr-only" aria-label={o.title ?? o.label} checked={on} onChange={() => onChange(on ? values.filter(v => v !== o.value) : [...values, o.value])} />
              {o.label}
            </label>
          );
        })}
      </div>
    </fieldset>
  );
}
