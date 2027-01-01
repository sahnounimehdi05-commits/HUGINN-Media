/**
 * Lecture et vérification d'un fichier de sauvegarde, puis remplacement complet de la base (CONCEPTION.md §5.4).
 * Étapes : taille → JSON → format/version → empreinte → migration → validation de chaque enregistrement
 * → contrôle d'intégrité → aperçu → instantané → transaction unique → vérification après coup.
 */
import { TABLES, TABLE_NAMES } from '../../domain/registry';
import { checkIntegrity, type Dataset } from '../../domain/integrity';
import { CURRENT_SCHEMA_VERSION, MIGRATIONS, MigrationError, migrateDataset, type Migration } from '../../domain/migrations';
import { MetaSchema, SettingsSchema, type Meta, type Settings } from '../../domain/schemas/system';
import type { LifeOsDB } from '../db';
import { systemClock, type Clock } from '../clock';
import { EXPORT_TABLES, canonicalize, sha256Hex, type ExportData } from './canonical';
import { EXPORT_FORMAT } from './exportFile';
import { createSnapshot } from './snapshots';
import { readAll } from './exportFile';
import { backupReducer } from '../../domain/backupState';

export const MAX_IMPORT_BYTES = 50 * 1024 * 1024;
const MAX_LISTED_ERRORS = 20;

export interface ImportPreview {
  exportedAt: string | null; appVersion: string | null; schemaVersion: number;
  counts: Record<string, number>; total: number; checksumOk: boolean; migratedFrom: number | null;
}
export type ParseResult =
  | { ok: true; data: ExportData; preview: ImportPreview }
  | { ok: false; error: string; details?: string[] };

export interface ParseOptions { allowChecksumMismatch?: boolean; currentVersion?: number; migrations?: Record<number, Migration> }

export async function parseBackupText(text: string, opts: ParseOptions = {}): Promise<ParseResult> {
  const current = opts.currentVersion ?? CURRENT_SCHEMA_VERSION;
  if (new TextEncoder().encode(text).length > MAX_IMPORT_BYTES) return { ok: false, error: 'Fichier trop volumineux (plus de 50 Mo).' };
  if (!text.trim()) return { ok: false, error: 'Le fichier est vide.' };
  let json: unknown;
  try { json = JSON.parse(text); } catch { return { ok: false, error: 'Ce fichier n\'est pas un JSON valide (il est peut-être tronqué ou d\'un autre type).' }; }
  if (!json || typeof json !== 'object' || Array.isArray(json)) return { ok: false, error: 'Ce fichier n\'est pas une sauvegarde LIFE OS.' };
  const f = json as Record<string, unknown>;
  if (f.format !== EXPORT_FORMAT) return { ok: false, error: 'Ce fichier n\'est pas une sauvegarde LIFE OS (format inconnu).' };
  if (typeof f.schemaVersion !== 'number' || !Number.isInteger(f.schemaVersion)) return { ok: false, error: 'Version de schéma absente ou invalide.' };
  if (!f.data || typeof f.data !== 'object' || Array.isArray(f.data)) return { ok: false, error: 'Contenu « data » absent.' };
  const rawData = f.data as Record<string, unknown>;
  for (const [k, v] of Object.entries(rawData)) if (!Array.isArray(v)) return { ok: false, error: `Table « ${k} » invalide.` };

  // Empreinte (calculée sur les données telles qu'exportées, avant toute migration).
  let checksumOk = false;
  try {
    const sum = f.checksum as { algo?: string; value?: string } | undefined;
    checksumOk = sum?.algo === 'SHA-256' && sum.value === (await sha256Hex(canonicalize(rawData as Record<string, unknown[]>)));
  } catch (e) { return { ok: false, error: `Contenu invalide : ${(e as Error).message}.` }; }
  if (!checksumOk && !opts.allowChecksumMismatch) {
    return { ok: false, error: 'L\'empreinte du fichier ne correspond pas à son contenu : il a été modifié ou abîmé.' };
  }

  let data: Record<string, unknown[]>;
  try { data = migrateDataset(rawData as Record<string, unknown[]>, f.schemaVersion, current, opts.migrations ?? MIGRATIONS); }
  catch (e) { return { ok: false, error: e instanceof MigrationError ? e.message : 'Migration impossible.' }; }

  const unknownTables = Object.keys(data).filter(k => !(EXPORT_TABLES as readonly string[]).includes(k));
  if (unknownTables.length) return { ok: false, error: `Tables inconnues : ${unknownTables.join(', ')}.` };
  const full = Object.fromEntries(EXPORT_TABLES.map(t => [t, (data[t] ?? []) as Record<string, unknown>[]])) as ExportData;

  // Validation de chaque enregistrement.
  const details: string[] = [];
  for (const t of TABLE_NAMES) full[t].forEach((r, i) => {
    const res = TABLES[t].schema.safeParse(r);
    if (!res.success && details.length < MAX_LISTED_ERRORS) {
      const iss = res.error.issues[0]!;
      details.push(`${TABLES[t].label} n°${i + 1}${typeof r.id === 'string' ? ` (${r.id.slice(0, 8)})` : ''} : ${iss.path.join('.') || 'enregistrement'} — ${iss.message}`);
    }
  });
  if (full.settings.length > 1 || full.meta.length > 1) details.push('Réglages ou métadonnées en plusieurs exemplaires.');
  for (const s of full.settings) if (!SettingsSchema.safeParse(s).success) details.push('Réglages invalides.');
  for (const m of full.meta) if (!MetaSchema.safeParse(m).success) details.push('Métadonnées invalides.');
  if (details.length) return { ok: false, error: 'Certains enregistrements sont invalides.', details };

  const issues = checkIntegrity(full as unknown as Dataset, { maxIssues: MAX_LISTED_ERRORS });
  if (issues.length) return { ok: false, error: 'Le fichier contient des incohérences.', details: issues.map(i => `${i.table}${i.id ? ` (${i.id.slice(0, 8)})` : ''} : ${i.message}`) };

  const counts = Object.fromEntries(TABLE_NAMES.map(t => [t, full[t].length]));
  return {
    ok: true, data: full,
    preview: {
      exportedAt: typeof f.exportedAt === 'string' ? f.exportedAt : null, appVersion: typeof f.appVersion === 'string' ? f.appVersion : null,
      schemaVersion: f.schemaVersion, counts, total: Object.values(counts).reduce((a, b) => a + b, 0), checksumOk,
      migratedFrom: f.schemaVersion < current ? f.schemaVersion : null,
    },
  };
}

export type ApplyResult = { ok: true; snapshotId: string } | { ok: false; error: string; snapshotId: string | null };

/**
 * Remplace TOUTE la base par les données vérifiées, en une transaction (tout ou rien).
 * Conservés de l'appareil actuel : l'état de sauvegarde (il décrit CET appareil) et les métadonnées (identifiant d'appareil).
 * `failAfterTable` sert uniquement aux tests : il simule une panne au milieu de l'écriture.
 */
export async function applyImport(db: LifeOsDB, data: ExportData, opts: { clock?: Clock; failAfterTable?: string; snapshotReason?: string } = {}): Promise<ApplyResult> {
  const clock = opts.clock ?? systemClock;
  const snapshotId = await createSnapshot(db, opts.snapshotReason ?? 'avant import', clock);
  try {
    await db.transaction('rw', EXPORT_TABLES.map(t => db.table(t)), async () => {
      const curSettings = (await db.settings.get('settings')) as Settings;
      const curMeta = (await db.meta.get('meta')) as Meta;
      for (const t of TABLE_NAMES) {
        await db.table(t).clear();
        await db.table(t).bulkAdd(data[t]);
        if (opts.failAfterTable === t) throw new Error('panne simulée');
      }
      const fileSettings = data.settings[0] as Settings | undefined;
      const at = clock.now().toISOString();
      const settings = SettingsSchema.parse({
        ...(fileSettings ?? curSettings), id: 'settings', updatedAt: at,
        backup: backupReducer(curSettings.backup, { type: 'change' }),
      });
      await db.settings.put(settings);
      await db.meta.put({ ...curMeta, updatedAt: at });
    });
  } catch (e) {
    return { ok: false, error: `L'import a échoué, la base n'a pas été modifiée (${(e as Error).message}).`, snapshotId };
  }
  // Vérification après coup.
  const after = await readAll(db);
  const mismatch = TABLE_NAMES.filter(t => after[t].length !== data[t].length);
  const issues = checkIntegrity(after as unknown as Dataset);
  if (mismatch.length || issues.length) {
    return { ok: false, error: `Vérification après import en échec (${mismatch.length ? `nombres différents : ${mismatch.join(', ')}` : issues[0]!.message}). Tu peux revenir à l'état d'avant.`, snapshotId };
  }
  return { ok: true, snapshotId };
}
