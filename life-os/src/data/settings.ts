/** Réglages et métadonnées : création au premier lancement, lecture, mise à jour validée. */
import { initialBackupState, backupReducer, type BackupEvent } from '../domain/backupState';
import { CURRENT_SCHEMA_VERSION } from '../domain/migrations';
import { SettingsSchema, type Settings } from '../domain/schemas/system';
import type { LifeOsDB } from './db';
import { newId, systemClock, type Clock } from './clock';

export const defaultSettings = (at: string): Settings => ({
  id: 'settings', updatedAt: at, displayName: '', weekStartsOn: 1, dayStartHour: 0, theme: 'system', backupReminderDays: 7,
  backup: initialBackupState(),
});

/** Crée réglages et métadonnées s'ils n'existent pas (aucune donnée utilisateur n'est créée). */
export async function ensureInitialized(db: LifeOsDB, clock: Clock = systemClock): Promise<void> {
  await db.transaction('rw', db.settings, db.meta, async () => {
    const at = clock.now().toISOString();
    if (!(await db.settings.get('settings'))) await db.settings.put(defaultSettings(at));
    if (!(await db.meta.get('meta'))) await db.meta.put({ id: 'meta', updatedAt: at, schemaVersion: CURRENT_SCHEMA_VERSION, deviceId: newId(), installedAt: at });
  });
}

export async function getSettings(db: LifeOsDB): Promise<Settings> {
  const s = await db.settings.get('settings');
  if (!s) throw new Error('réglages absents : ensureInitialized() n\'a pas été appelé');
  return s;
}

export type SettingsPatch = Partial<Omit<Settings, 'id' | 'updatedAt' | 'backup'>>;

export async function updateSettings(db: LifeOsDB, patch: SettingsPatch, clock: Clock = systemClock): Promise<Settings> {
  return db.transaction('rw', db.settings, async () => {
    const next = SettingsSchema.parse({ ...(await getSettings(db)), ...patch, updatedAt: clock.now().toISOString() });
    await db.settings.put(next);
    return next;
  });
}

/** Applique un événement de sauvegarde (domain/backupState) aux réglages. Ne compte pas comme une modification. */
export async function applyBackupEvent(db: LifeOsDB, ev: BackupEvent, clock: Clock = systemClock): Promise<Settings> {
  return db.transaction('rw', db.settings, async () => {
    const cur = await getSettings(db);
    const next = SettingsSchema.parse({ ...cur, backup: backupReducer(cur.backup, ev), updatedAt: clock.now().toISOString() });
    await db.settings.put(next);
    return next;
  });
}
