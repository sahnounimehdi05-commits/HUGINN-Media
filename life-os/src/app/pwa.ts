/** Enregistrement du Service Worker : l'app se met en cache pour fonctionner hors ligne (pas les données). */
import { useEffect, useState } from 'react';

export function usePwa() {
  const [state, setState] = useState<{ needRefresh: boolean; offlineReady: boolean; update?: () => void }>({ needRefresh: false, offlineReady: false });
  useEffect(() => {
    if (import.meta.env.DEV || !('serviceWorker' in navigator)) return;
    let cancelled = false;
    import('virtual:pwa-register').then(({ registerSW }) => {
      const update = registerSW({
        onNeedRefresh: () => !cancelled && setState(s => ({ ...s, needRefresh: true })),
        onOfflineReady: () => !cancelled && setState(s => ({ ...s, offlineReady: true })),
      });
      if (!cancelled) setState(s => ({ ...s, update: () => void update(true) }));
    });
    return () => { cancelled = true; };
  }, []);
  return state;
}
