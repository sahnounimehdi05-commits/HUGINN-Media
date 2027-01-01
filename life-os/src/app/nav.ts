/**
 * Entrées de navigation. Un module pas encore construit est affiché comme « à venir » et n'est PAS cliquable :
 * aucune page vide ne se fait passer pour une fonctionnalité (CONCEPTION.md §7, règle « pas de faux écrans »).
 */
import { BookOpen, CalendarDays, CheckSquare, Flag, HeartPulse, House, MoreHorizontal, RotateCcw, Settings, Sprout, Trash2, type LucideIcon } from 'lucide-react';

export interface NavItem { label: string; to: string; icon: LucideIcon; ready: boolean; stage?: number }

export const MAIN_NAV: NavItem[] = [
  { label: 'Aujourd\'hui', to: '/', icon: House, ready: true },
  { label: 'Calendrier', to: '/calendrier', icon: CalendarDays, ready: false, stage: 3 },
  { label: 'Habitudes', to: '/habitudes', icon: Sprout, ready: true },
  { label: 'Tâches', to: '/taches', icon: CheckSquare, ready: true },
  { label: 'Objectifs', to: '/objectifs', icon: Flag, ready: false, stage: 3 },
  { label: 'Santé', to: '/sante', icon: HeartPulse, ready: false, stage: 4 },
  { label: 'Journal', to: '/journal', icon: BookOpen, ready: false, stage: 4 },
  { label: 'Bilan', to: '/bilan', icon: RotateCcw, ready: false, stage: 5 },
];
export const SYSTEM_NAV: NavItem[] = [
  { label: 'Réglages', to: '/reglages', icon: Settings, ready: true },
  { label: 'Corbeille', to: '/corbeille', icon: Trash2, ready: true },
];
/** Barre du bas sur mobile : 4 entrées + « Plus ». */
export const MOBILE_NAV: NavItem[] = [
  MAIN_NAV[0]!, MAIN_NAV[1]!, MAIN_NAV[2]!, MAIN_NAV[6]!,
  { label: 'Plus', to: '/plus', icon: MoreHorizontal, ready: true },
];
