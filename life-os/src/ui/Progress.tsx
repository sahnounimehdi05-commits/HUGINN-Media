/** Barre de progression : vide (et non « 0 % ») quand il n'y a pas de donnée. Le texte est toujours donné à côté. */
export function ProgressBar({ ratio, label }: { ratio: number | null; label: string }) {
  return (
    <div role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={100} aria-valuenow={ratio === null ? undefined : Math.round(ratio * 100)} aria-valuetext={label}
      className="h-2 w-full overflow-hidden rounded-full bg-sunken">
      {ratio !== null && <div className="h-full rounded-full bg-sage transition-[width] duration-200 ease-soft" style={{ width: `${Math.max(0, Math.min(1, ratio)) * 100}%` }} />}
    </div>
  );
}
