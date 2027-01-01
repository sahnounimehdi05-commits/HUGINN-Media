/** Icônes proposées pour les habitudes et domaines (nom stocké en base → composant). */
import {
  Apple, Bed, BookOpen, Brain, Droplet, Dumbbell, Footprints, GraduationCap, Heart, Leaf, Moon, Music, PenLine,
  PiggyBank, Pill, Sprout, Sun, Timer, type LucideIcon,
} from 'lucide-react';

export const ICONS: Record<string, { icon: LucideIcon; label: string }> = {
  sprout: { icon: Sprout, label: 'Pousse' }, leaf: { icon: Leaf, label: 'Feuille' }, droplet: { icon: Droplet, label: 'Eau' },
  footprints: { icon: Footprints, label: 'Marche' }, dumbbell: { icon: Dumbbell, label: 'Sport' }, book: { icon: BookOpen, label: 'Lecture' },
  study: { icon: GraduationCap, label: 'Études' }, brain: { icon: Brain, label: 'Esprit' }, pen: { icon: PenLine, label: 'Écriture' },
  moon: { icon: Moon, label: 'Soir' }, sun: { icon: Sun, label: 'Matin' }, bed: { icon: Bed, label: 'Sommeil' },
  apple: { icon: Apple, label: 'Alimentation' }, heart: { icon: Heart, label: 'Cœur' }, pill: { icon: Pill, label: 'Traitement' },
  timer: { icon: Timer, label: 'Minuteur' }, music: { icon: Music, label: 'Musique' }, money: { icon: PiggyBank, label: 'Finances' },
};
export const iconFor = (name: unknown): LucideIcon => ICONS[String(name)]?.icon ?? Sprout;

export const COLORS: { value: string; label: string; swatch: string }[] = [
  { value: 'sage', label: 'Sauge', swatch: '#8FA382' }, { value: 'olive', label: 'Olive', swatch: '#9C9A6A' },
  { value: 'sand', label: 'Sable', swatch: '#CDB791' }, { value: 'clay', label: 'Argile', swatch: '#C08A76' },
  { value: 'lavender', label: 'Lavande', swatch: '#A39BB8' }, { value: 'mist', label: 'Brume', swatch: '#93A9AE' },
  { value: 'rose', label: 'Rose', swatch: '#C69A9E' }, { value: 'ochre', label: 'Ocre', swatch: '#C49A52' },
];
export const swatch = (v: unknown) => COLORS.find(c => c.value === v)?.swatch ?? '#ccc';
