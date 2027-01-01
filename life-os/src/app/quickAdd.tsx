/**
 * Bouton « + » global (CONCEPTION.md §3 Navigation) : ajout rapide depuis n'importe quel écran.
 * Raccourci clavier « n » sur ordinateur (hors saisie de texte).
 */
import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { CalendarDays, CheckSquare, Flag, Sprout, type LucideIcon } from 'lucide-react';
import { Sheet } from '../ui/Dialog';
import { TaskForm } from '../features/tasks/TaskForm';
import { HabitForm } from '../features/habits/HabitForm';
import { EventForm } from '../features/calendar/EventForm';
import { GoalForm } from '../features/goals/GoalForm';

export interface QuickAction { key: string; label: string; icon: LucideIcon; render: (close: () => void) => ReactNode }

const BASE_ACTIONS: QuickAction[] = [
  { key: 'task', label: 'Une tâche', icon: CheckSquare, render: close => <TaskForm open onOpenChange={o => !o && close()} /> },
  { key: 'habit', label: 'Une habitude', icon: Sprout, render: close => <HabitForm open onOpenChange={o => !o && close()} /> },
  { key: 'event', label: 'Un événement', icon: CalendarDays, render: close => <EventForm open onOpenChange={o => !o && close()} /> },
  { key: 'goal', label: 'Un objectif', icon: Flag, render: close => <GoalForm open onOpenChange={o => !o && close()} /> },
];
/** Les étapes suivantes ajoutent leurs actions ici (événement, journal, santé). */
export const QUICK_ACTIONS: QuickAction[] = [...BASE_ACTIONS];

const Ctx = createContext<{ open: (key?: string) => void } | null>(null);
export const useQuickAdd = () => useContext(Ctx)!;

export function QuickAddProvider({ children }: { children: ReactNode }) {
  const [menu, setMenu] = useState(false);
  const [active, setActive] = useState<string | null>(null);
  const open = (key?: string) => (key ? setActive(key) : setMenu(true));
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement;
      if (e.key !== 'n' || e.metaKey || e.ctrlKey || e.altKey || t.closest('input,textarea,select,[contenteditable],[role=dialog]')) return;
      e.preventDefault();
      setMenu(true);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);
  const action = QUICK_ACTIONS.find(a => a.key === active);
  return (
    <Ctx.Provider value={{ open }}>
      {children}
      <Sheet open={menu} onOpenChange={setMenu} title="Ajouter">
        <div className="grid grid-cols-2 gap-3 pb-2 sm:grid-cols-3">
          {QUICK_ACTIONS.map(({ key, label, icon: Icon }) => (
            <button key={key} type="button" onClick={() => { setMenu(false); setActive(key); }}
              className="flex min-h-24 cursor-pointer flex-col items-center justify-center gap-2 rounded-md border border-line bg-bg text-ink hover:bg-sunken">
              <Icon size={22} strokeWidth={1.6} aria-hidden className="text-sage-deep" />{label}
            </button>
          ))}
        </div>
      </Sheet>
      {action?.render(() => setActive(null))}
    </Ctx.Provider>
  );
}
