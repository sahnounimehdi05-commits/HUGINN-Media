/** Plante à 5 stades (graine → en fleurs), dessin SVG simple. Décorative : le stade est aussi écrit. */
export function Plant({ stage, size = 40 }: { stage: number; size?: number }) {
  const s = Math.max(0, Math.min(4, stage));
  return (
    <svg width={size} height={size} viewBox="0 0 40 40" aria-hidden className="shrink-0">
      <path d="M8 34h24" stroke="var(--lo-line)" strokeWidth="2" strokeLinecap="round" />
      {s === 0 && <ellipse cx="20" cy="31" rx="3.2" ry="2.2" fill="var(--lo-honey)" />}
      {s >= 1 && <path d={`M20 34V${s >= 3 ? 12 : s === 2 ? 19 : 25}`} stroke="var(--lo-sage-deep)" strokeWidth="2" strokeLinecap="round" />}
      {s >= 1 && <path d="M20 27c-4-1-6-4-6-7 4 0 6 3 6 7z" fill="var(--lo-sage)" />}
      {s >= 2 && <path d="M20 22c4-1 6-4 6-7-4 0-6 3-6 7z" fill="var(--lo-sage-mid)" />}
      {s >= 3 && <path d="M20 17c-3.5-.5-5.5-3-5.5-6 3.5 0 5.5 2.5 5.5 6z" fill="var(--lo-sage)" />}
      {s >= 4 && <g fill="var(--lo-clay)"><circle cx="20" cy="9" r="3" /><circle cx="16.5" cy="10.5" r="2" /><circle cx="23.5" cy="10.5" r="2" /></g>}
    </svg>
  );
}
