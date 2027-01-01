import { forwardRef, type ButtonHTMLAttributes } from 'react';
import { cx } from './cx';

type Variant = 'primary' | 'secondary' | 'quiet' | 'danger';
export interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> { variant?: Variant; size?: 'md' | 'sm' }

const styles: Record<Variant, string> = {
  primary: 'bg-sage text-on-sage border border-sage hover:brightness-95',
  secondary: 'bg-transparent text-ink border border-line hover:bg-sunken',
  quiet: 'bg-transparent text-ink-soft border border-transparent hover:text-ink hover:bg-sunken',
  danger: 'bg-transparent text-clay border border-clay/40 hover:bg-clay/8',
};

/** Un seul bouton « primary » par écran (CONCEPTION.md §9.5). Hauteur ≥ 44 px (cible tactile). */
export const Button = forwardRef<HTMLButtonElement, ButtonProps>(({ variant = 'secondary', size = 'md', className, type = 'button', ...rest }, ref) => (
  <button
    ref={ref}
    type={type}
    className={cx(
      'inline-flex items-center justify-center gap-2 rounded-full font-medium transition-[background,filter,color] duration-150 ease-soft',
      'disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer select-none',
      size === 'md' ? 'min-h-11 px-5 text-[15px]' : 'min-h-11 px-4 text-sm',
      styles[variant], className,
    )}
    {...rest}
  />
));
Button.displayName = 'Button';
