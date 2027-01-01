import { Link } from 'react-router';
import { backupReminderDue } from '../../domain/backupState';
import type { Settings } from '../../domain/schemas/system';
import { Banner } from '../../ui/Layout';
import { plural, relativeDays } from '../../ui/format';

/** Rappel de sauvegarde, calme et factuel (CONCEPTION.md §5.2). Rien n'est affiché s'il n'y a rien à protéger. */
export function BackupBanner({ settings, now }: { settings: Settings; now: Date }) {
  const b = settings.backup;
  if (b.auto.status === 'needs-permission' || b.auto.status === 'error') {
    return (
      <Banner tone="warn" action={<Link className="font-medium text-sage-deep underline underline-offset-4" to="/reglages">Voir</Link>}>
        {b.auto.status === 'needs-permission' ? 'La sauvegarde automatique attend ton autorisation d\'accès au dossier.' : 'La dernière sauvegarde automatique a échoué.'}
      </Banner>
    );
  }
  if (!backupReminderDue(b, now.getTime(), settings.backupReminderDays)) return null;
  return (
    <Banner tone="warn" action={<Link className="font-medium text-sage-deep underline underline-offset-4" to="/reglages">Sauvegarder</Link>}>
      {b.lastBackupConfirmedAt
        ? <>Dernière sauvegarde {relativeDays(b.lastBackupConfirmedAt, now.getTime())} — {plural(b.changesSinceConfirmed, 'modification', 'modifications')} depuis.</>
        : <>Tes données ne sont encore sauvegardées nulle part ailleurs que dans ce navigateur.</>}
    </Banner>
  );
}
