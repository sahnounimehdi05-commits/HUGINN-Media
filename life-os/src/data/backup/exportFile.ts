/** Lecture complète de la base et construction du fichier d'export (CONCEPTION.md §5.3). */
import { CURRENT_SCHEMA_VERSION } from '../../domain/migrations';
import type { LifeOsDB } from '../db';
import { systemClock, type Clock } from '../clock';
import { EXPORT_TABLES, canonicalize, sha256Hex, type ExportData } from './canonical';

export const APP_VERSION = '0.1.0';
export const EXPORT_FORMAT = 'life-os-export';

export interface ExportFile {
  format: typeof EXPORT_FORMAT;
  schemaVersion: number;
  appVersion: string;
  exportedAt: string;
  deviceId: string;
  counts: Record<string, number>;
  checksum: { algo: 'SHA-256'; value: string };
  data: ExportData;
}

/** Toutes les tables exportées, éléments en corbeille compris (restauration fidèle). */
export async function readAll(db: LifeOsDB): Promise<ExportData> {
  const out = {} as ExportData;
  for (const t of EXPORT_TABLES) out[t] = (await db.table(t).toArray()) as Record<string, unknown>[];
  return out;
}

export async function buildExportFile(db: LifeOsDB, clock: Clock = systemClock): Promise<{ file: ExportFile; text: string; fileName: string }> {
  const data = await readAll(db);
  const meta = data.meta[0] as { deviceId: string } | undefined;
  const at = clock.now();
  const file: ExportFile = {
    format: EXPORT_FORMAT,
    schemaVersion: CURRENT_SCHEMA_VERSION,
    appVersion: APP_VERSION,
    exportedAt: at.toISOString(),
    deviceId: meta?.deviceId ?? 'inconnu',
    counts: Object.fromEntries(EXPORT_TABLES.map(t => [t, data[t].length])),
    checksum: { algo: 'SHA-256', value: await sha256Hex(canonicalize(data)) },
    data,
  };
  const pad = (n: number) => String(n).padStart(2, '0');
  const stamp = `${at.getFullYear()}-${pad(at.getMonth() + 1)}-${pad(at.getDate())}-${pad(at.getHours())}${pad(at.getMinutes())}`;
  return { file, text: JSON.stringify(file, null, 1), fileName: `life-os-${stamp}.json` };
}
