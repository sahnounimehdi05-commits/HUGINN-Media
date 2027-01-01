/**
 * Instantanés internes avant import, restauration ou migration (CONCEPTION.md §5.2).
 * Ils vivent dans la même base : ils servent à ANNULER une opération, ce ne sont PAS des sauvegardes.
 */
import { CURRENT_SCHEMA_VERSION } from '../../domain/migrations';
import type { LifeOsDB } from '../db';
import { newId, systemClock, type Clock } from '../clock';
import { canonicalize, sha256Hex } from './canonical';
import { readAll } from './exportFile';
import { applyImport } from './importFile';

export const MAX_SNAPSHOTS = 3;

export async function createSnapshot(db: LifeOsDB, reason: string, clock: Clock = systemClock): Promise<string> {
  const content = canonicalize(await readAll(db));
  const checksum = await sha256Hex(content); // hors transaction : aucune attente étrangère à Dexie dans une transaction
  const id = newId();
  await db.transaction('rw', db.snapshots, async () => {
    await db.snapshots.add({ id, createdAt: clock.now().toISOString(), reason, schemaVersion: CURRENT_SCHEMA_VERSION, checksum, content });
    const all = await db.snapshots.orderBy('createdAt').toArray();
    for (const old of all.slice(0, Math.max(0, all.length - MAX_SNAPSHOTS))) await db.snapshots.delete(old.id);
  });
  return id;
}

export async function listSnapshots(db: LifeOsDB) {
  return (await db.snapshots.orderBy('createdAt').reverse().toArray()).map(({ content, ...s }) => ({ ...s, size: content.length }));
}

/** Revient à l'état d'un instantané (après vérification de son empreinte). Crée lui-même un instantané de l'état actuel. */
export async function restoreSnapshot(db: LifeOsDB, id: string, clock: Clock = systemClock) {
  const snap = await db.snapshots.get(id);
  if (!snap) return { ok: false as const, error: 'Instantané introuvable.', snapshotId: null };
  if ((await sha256Hex(snap.content)) !== snap.checksum) return { ok: false as const, error: 'Instantané abîmé : empreinte incorrecte.', snapshotId: null };
  return applyImport(db, JSON.parse(snap.content), { clock, snapshotReason: 'avant retour à un instantané' });
}
