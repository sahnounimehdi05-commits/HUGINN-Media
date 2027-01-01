import { CalendarPage } from '../features/calendar/CalendarPage';
import { GoalDetail } from '../features/goals/GoalDetail';
import { GoalsPage } from '../features/goals/GoalsPage';
import { createHashRouter, RouterProvider } from 'react-router';
import { DataProvider } from './data';
import { useSettings } from './hooks';
import { TodayProvider } from './today';
import { useThemeEffect } from './theme';
import { useAutoBackupTriggers } from './autoBackupTriggers';
import { Shell } from './Shell';
import { TodayPage } from '../features/today/TodayPage';
import { SettingsPage } from '../features/settings/SettingsPage';
import { TrashPage } from '../features/trash/TrashPage';
import { MorePage } from '../features/placeholder/MorePage';
import { NotFound } from '../features/placeholder/NotFound';
import { HabitsPage } from '../features/habits/HabitsPage';
import { HabitDetail } from '../features/habits/HabitDetail';
import { TasksPage } from '../features/tasks/TasksPage';
import { QuickAddProvider } from './quickAdd';

// Routeur à « hash » : fonctionne sur tout hébergement statique et hors ligne, sans configuration serveur.
const router = createHashRouter([
  {
    element: <QuickAddProvider><Shell /></QuickAddProvider>,
    children: [
      { path: '/', element: <TodayPage /> },
      { path: '/habitudes', element: <HabitsPage /> },
      { path: '/habitudes/:id', element: <HabitDetail /> },
      { path: '/taches', element: <TasksPage /> },
      { path: '/calendrier', element: <CalendarPage /> },
      { path: '/objectifs', element: <GoalsPage /> },
      { path: '/objectifs/:id', element: <GoalDetail /> },
      { path: '/reglages', element: <SettingsPage /> },
      { path: '/corbeille', element: <TrashPage /> },
      { path: '/plus', element: <MorePage /> },
      { path: '*', element: <NotFound /> },
    ],
  },
]);

function Root() {
  const settings = useSettings();
  useThemeEffect(settings?.theme);
  useAutoBackupTriggers(settings);
  if (!settings) return null;
  return (
    <TodayProvider dayStartHour={settings.dayStartHour}>
      <RouterProvider router={router} />
    </TodayProvider>
  );
}

export function App() {
  return (
    <DataProvider>
      <Root />
    </DataProvider>
  );
}
