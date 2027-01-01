import { useEffect } from 'react';

/** Applique le thème sur <html data-theme> : « system » suit le réglage clair/sombre de l'appareil. */
export function useThemeEffect(theme: 'system' | 'jour' | 'soir' | undefined) {
  useEffect(() => {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const apply = () => {
      const resolved = theme === 'system' || !theme ? (mq.matches ? 'soir' : 'jour') : theme;
      document.documentElement.dataset.theme = resolved;
      document.querySelector('meta[name="theme-color"]')?.setAttribute('content', resolved === 'soir' ? '#23211D' : '#F6F1E7');
    };
    apply();
    mq.addEventListener('change', apply);
    return () => mq.removeEventListener('change', apply);
  }, [theme]);
}
