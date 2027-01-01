import { Link } from 'react-router';
import { useSettings } from '../../app/hooks';
import { useToday } from '../../app/today';
import { PageHeader } from '../../ui/Layout';
import { formatLongDate } from '../../ui/format';
import { BackupBanner } from '../backup/BackupBanner';

const greeting = (h: number) => (h >= 18 || h < 5 ? 'Bonsoir' : 'Bonjour');

/**
 * Étape 1 : la page n'affiche que ce qui existe vraiment (date logique, état de sauvegarde).
 * Habitudes, tâches et agenda du jour arrivent aux étapes 2 et 3 : on le dit, sans contenu factice.
 */
export function TodayPage() {
  const settings = useSettings();
  const today = useToday();
  if (!settings) return null;
  const name = settings.displayName.trim();
  return (
    <>
      <PageHeader eyebrow={formatLongDate(today.date)} title={`${greeting(today.now.getHours())}${name ? `, ${name}` : ''}`} />
      <div className="space-y-4">
        <BackupBanner settings={settings} now={today.now} />
        <section className="rounded-lg border border-dashed border-line px-6 py-10 text-center">
          <h2 className="text-[22px]">Ta journée s'affichera ici</h2>
          <p className="mx-auto mt-3 max-w-[52ch] text-ink-soft">
            LIFE OS se construit par étapes. Les fondations sont en place : tes données restent sur cet appareil,
            l'app fonctionne hors ligne et tu peux sauvegarder ou restaurer un fichier. Les habitudes arrivent à la prochaine étape.
          </p>
          <p className="mt-6"><Link to="/reglages" className="font-medium text-sage-deep underline underline-offset-4">Configurer tes réglages</Link></p>
        </section>
      </div>
    </>
  );
}
