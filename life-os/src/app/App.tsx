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

// Routeur à « hash » : fonctionne sur tout hébergement statique et hors ligne, sans configuration serveur.
const router = createHashRouter([
  {
    element: <Shell />,
    children: [
      { path: '/', element: <TodayPage /> },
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
