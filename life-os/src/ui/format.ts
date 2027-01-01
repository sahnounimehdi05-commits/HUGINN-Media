/** Formats d'affichage en français. Les LocalDate sont affichées sans conversion de fuseau. */
import type { LocalDate } from '../domain/dates';

const ldToDate = (ld: LocalDate) => { const [y, m, d] = ld.split('-').map(Number); return new Date(Date.UTC(y!, m! - 1, d!)); };
const longDate = new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const dateTime = new Intl.DateTimeFormat('fr-FR', { day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' });

export const formatLongDate = (ld: LocalDate) => longDate.format(ldToDate(ld));
export const formatInstant = (iso: string | null | undefined) => (iso ? dateTime.format(new Date(iso)) : '—');
export const formatBytes = (n: number) => (n < 1024 ? `${n} o` : n < 1024 ** 2 ? `${(n / 1024).toFixed(0)} Ko` : `${(n / 1024 ** 2).toFixed(1).replace('.', ',')} Mo`);
export const plural = (n: number, one: string, many: string) => `${n} ${n > 1 ? many : one}`;
export function relativeDays(iso: string, nowMs: number) {
  const d = Math.floor((nowMs - Date.parse(iso)) / 86_400_000);
  return d <= 0 ? 'aujourd\'hui' : d === 1 ? 'hier' : `il y a ${d} jours`;
}
