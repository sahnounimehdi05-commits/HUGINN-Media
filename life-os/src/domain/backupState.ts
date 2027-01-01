/** État de sauvegarde : fichier généré ≠ sauvegarde confirmée (CONCEPTION.md §5.1, §5.2). */
export type AutoStatus = 'unsupported' | 'off' | 'ok' | 'needs-permission' | 'error';
export type AutoError = 'permission-denied' | 'permission-expired' | 'write-interrupted' | 'verify-failed' | 'io-error';
export interface BackupState {
  lastExportGeneratedAt: string | null;
  lastBackupConfirmedAt: string | null;
  confirmedVia: 'user' | 'auto-folder' | null;
  changesSinceConfirmed: number;
  auto: { enabled: boolean; status: AutoStatus; folderName: string | null; lastSuccessAt: string | null; lastError: AutoError | null };
}
export type BackupEvent =
  | { type: 'change'; count?: number }
  | { type: 'export-generated'; verified: boolean; at: string }
  | { type: 'user-confirmed-saved'; at: string }
  | { type: 'auto-write'; ok: true; at: string }
  | { type: 'auto-write'; ok: false; error: AutoError }
  | { type: 'auto-configured'; enabled: boolean; folderName: string | null; supported: boolean };

export const initialBackupState = (): BackupState => ({
  lastExportGeneratedAt: null, lastBackupConfirmedAt: null, confirmedVia: null, changesSinceConfirmed: 0,
  auto: { enabled: false, status: 'off', folderName: null, lastSuccessAt: null, lastError: null },
});

export function backupReducer(s: BackupState, ev: BackupEvent): BackupState {
  switch (ev.type) {
    case 'change':
      return { ...s, changesSinceConfirmed: s.changesSinceConfirmed + (ev.count ?? 1) };
    case 'export-generated':
      // Fichier produit et relu : ce n'est PAS une preuve qu'il a été conservé.
      return ev.verified ? { ...s, lastExportGeneratedAt: ev.at } : s;
    case 'user-confirmed-saved':
      return s.lastExportGeneratedAt ? { ...s, lastBackupConfirmedAt: ev.at, confirmedVia: 'user', changesSinceConfirmed: 0 } : s;
    case 'auto-write':
      if (ev.ok) {
        return { ...s, lastBackupConfirmedAt: ev.at, confirmedVia: 'auto-folder', changesSinceConfirmed: 0, auto: { ...s.auto, status: 'ok', lastSuccessAt: ev.at, lastError: null } };
      }
      return { ...s, auto: { ...s.auto, status: ev.error === 'permission-denied' || ev.error === 'permission-expired' ? 'needs-permission' : 'error', lastError: ev.error } };
    case 'auto-configured':
      return { ...s, auto: { ...s.auto, enabled: ev.enabled, folderName: ev.folderName, status: !ev.supported ? 'unsupported' : ev.enabled ? s.auto.status === 'ok' ? 'ok' : 'off' : 'off', lastError: null } };
  }
}

export function backupReminderDue(s: BackupState, nowMs: number, reminderDays = 7): boolean {
  if (s.changesSinceConfirmed === 0) return false;
  if (!s.lastBackupConfirmedAt) return true;
  return nowMs - Date.parse(s.lastBackupConfirmedAt) > reminderDays * 86_400_000;
}

/** Faut-il tenter une sauvegarde automatique maintenant ? (uniquement quand l'app est active, §5.2) */
export function autoBackupDue(s: BackupState, nowMs: number, opts: { trigger: 'launch' | 'foreground' | 'changes'; lastAttemptMs?: number | null }): boolean {
  if (!s.auto.enabled || s.auto.status === 'unsupported' || s.auto.status === 'needs-permission') return false;
  if (s.changesSinceConfirmed === 0 && s.lastBackupConfirmedAt) return false;
  const last = s.auto.lastSuccessAt ? Date.parse(s.auto.lastSuccessAt) : null;
  if (opts.trigger === 'changes') {
    const tooSoon = opts.lastAttemptMs != null && nowMs - opts.lastAttemptMs < 2 * 60_000;
    return s.changesSinceConfirmed >= 50 && !tooSoon;
  }
  return last === null || nowMs - last > 24 * 3_600_000;
}
