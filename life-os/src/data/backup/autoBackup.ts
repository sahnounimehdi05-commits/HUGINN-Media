/**
 * Sauvegarde automatique dans un dossier choisi — OPPORTUNISTE, et seulement si l'API File System Access existe
 * (aujourd'hui Chrome/Edge sur ordinateur ; pas Safari, Firefox ni iOS). CONCEPTION.md §5.2.
 * Jamais à la fermeture ni en arrière-plan. Un succès n'est compté qu'après relecture et empreinte vérifiée.
 */
import type { BackupEvent } from '../../domain/backupState';
import type { LifeOsDB } from '../db';
import { systemClock, type Clock } from '../clock';
import { applyBackupEvent } from '../settings';
import { buildExportFile } from './exportFile';
import { parseBackupText } from './importFile';

export const AUTO_PREFIX = 'life-os-auto-';
export const AUTO_KEEP = 14;

/** Sous-ensemble de FileSystemDirectoryHandle utilisé ici (permet des tests avec un faux dossier). */
export interface DirHandle {
  name: string;
  queryPermission(d: { mode: 'readwrite' }): Promise<PermissionState>;
  requestPermission(d: { mode: 'readwrite' }): Promise<PermissionState>;
  getFileHandle(name: string, o?: { create?: boolean }): Promise<{
    createWritable(): Promise<{ write(d: string): Promise<void>; close(): Promise<void>; abort?(): Promise<void> }>;
    getFile(): Promise<{ text(): Promise<string> }>;
  }>;
  removeEntry(name: string): Promise<void>;
  keys(): AsyncIterable<string>;
}

export const isAutoBackupSupported = (): boolean => typeof window !== 'undefined' && 'showDirectoryPicker' in window;

export async function storedFolder(db: LifeOsDB): Promise<DirHandle | null> {
  return ((await db.handles.get('backupFolder'))?.handle as DirHandle | undefined) ?? null;
}

/** Choix du dossier (doit être déclenché par un geste de l'utilisateur). */
export async function chooseBackupFolder(db: LifeOsDB): Promise<DirHandle> {
  const picker = (window as unknown as { showDirectoryPicker(o: object): Promise<DirHandle> }).showDirectoryPicker;
  const handle = await picker({ id: 'lifeos-backups', mode: 'readwrite' });
  await db.handles.put({ id: 'backupFolder', handle, name: handle.name });
  await applyBackupEvent(db, { type: 'auto-configured', enabled: true, folderName: handle.name, supported: true });
  return handle;
}

export async function disableAutoBackup(db: LifeOsDB): Promise<void> {
  await db.handles.delete('backupFolder');
  await applyBackupEvent(db, { type: 'auto-configured', enabled: false, folderName: null, supported: isAutoBackupSupported() });
}

/** Écrit une copie, la relit, vérifie l'empreinte, fait la rotation. Renvoie l'événement à appliquer. */
export async function writeAutoBackup(db: LifeOsDB, dir: DirHandle, clock: Clock = systemClock): Promise<BackupEvent> {
  const perm = await dir.queryPermission({ mode: 'readwrite' });
  if (perm !== 'granted') return { type: 'auto-write', ok: false, error: perm === 'denied' ? 'permission-denied' : 'permission-expired' };
  const { text, fileName } = await buildExportFile(db, clock);
  const name = AUTO_PREFIX + fileName.replace(/^life-os-/, '');
  let fh: Awaited<ReturnType<DirHandle['getFileHandle']>>;
  try {
    fh = await dir.getFileHandle(name, { create: true });
    const w = await fh.createWritable();
    try { await w.write(text); await w.close(); }
    catch (e) { await w.abort?.().catch(() => undefined); throw e; }
  } catch {
    await dir.removeEntry(name).catch(() => undefined);
    return { type: 'auto-write', ok: false, error: 'write-interrupted' };
  }
  try {
    const reread = await (await fh.getFile()).text();
    if (!(await parseBackupText(reread)).ok) throw new Error('verify');
  } catch {
    await dir.removeEntry(name).catch(() => undefined);
    return { type: 'auto-write', ok: false, error: 'verify-failed' };
  }
  try {
    const names: string[] = [];
    for await (const k of dir.keys()) if (k.startsWith(AUTO_PREFIX) && k.endsWith('.json')) names.push(k);
    names.sort().reverse();
    for (const old of names.slice(AUTO_KEEP)) await dir.removeEntry(old);
  } catch { /* la rotation est secondaire : l'écriture a réussi */ }
  return { type: 'auto-write', ok: true, at: clock.now().toISOString() };
}

/** Exécute une sauvegarde automatique et enregistre son résultat dans les réglages. */
export async function runAutoBackup(db: LifeOsDB, clock: Clock = systemClock): Promise<BackupEvent | null> {
  const dir = await storedFolder(db);
  if (!dir) return null;
  const ev = await writeAutoBackup(db, dir, clock);
  await applyBackupEvent(db, ev, clock);
  return ev;
}
