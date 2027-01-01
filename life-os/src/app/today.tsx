/**
 * « Aujourd'hui » = date logique de l'appareil (CONCEPTION.md §6.1, §6.3), calculée en UN seul endroit.
 * Recalculée au retour au premier plan, au focus, à la prochaine frontière de jour, et toutes les 60 s en secours.
 * Un changement de jour ne modifie AUCUNE donnée : il change seulement l'affichage.
 */
import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { logicalDate, type LocalDate } from '../domain/dates';
import { deviceTimeZone, wallOf } from '../domain/timezones';

export interface TodayInfo { date: LocalDate; timeZone: string; now: Date }
const Ctx = createContext<TodayInfo | null>(null);

export function computeToday(now: Date, dayStartHour: number, tz = deviceTimeZone()): TodayInfo {
  return { date: logicalDate(wallOf(now.getTime(), tz), dayStartHour), timeZone: tz, now };
}

export function TodayProvider({ dayStartHour, children }: { dayStartHour: number; children: ReactNode }) {
  const [info, setInfo] = useState(() => computeToday(new Date(), dayStartHour));
  useEffect(() => {
    const refresh = () => setInfo(prev => {
      const next = computeToday(new Date(), dayStartHour);
      return next.date === prev.date && next.timeZone === prev.timeZone ? prev : next;
    });
    refresh();
    let timer: ReturnType<typeof setTimeout>;
    const scheduleBoundary = () => {
      const n = new Date();
      const next = new Date(n.getFullYear(), n.getMonth(), n.getDate() + (n.getHours() >= dayStartHour ? 1 : 0), dayStartHour, 0, 1);
      timer = setTimeout(() => { refresh(); scheduleBoundary(); }, Math.min(next.getTime() - n.getTime(), 2 ** 31 - 1));
    };
    scheduleBoundary();
    const fallback = setInterval(refresh, 60_000);
    const onVis = () => { if (document.visibilityState === 'visible') refresh(); };
    document.addEventListener('visibilitychange', onVis);
    window.addEventListener('focus', refresh);
    return () => { clearTimeout(timer); clearInterval(fallback); document.removeEventListener('visibilitychange', onVis); window.removeEventListener('focus', refresh); };
  }, [dayStartHour]);
  return <Ctx.Provider value={info}>{children}</Ctx.Provider>;
}

export function useToday(): TodayInfo {
  const c = useContext(Ctx);
  if (!c) throw new Error('useToday hors de TodayProvider');
  return c;
}
