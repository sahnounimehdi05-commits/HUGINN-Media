/**
 * Migrations de DONNÉES (fonctions pures), partagées entre la base et les fichiers importés (CONCEPTION.md §4.7).
 * Chaque migration transforme un jeu de données de la version n vers n+1.
 * Les changements d'INDEX Dexie sont déclarés séparément dans data/db.ts.
 */
export const CURRENT_SCHEMA_VERSION = 1;

export type RawDataset = Record<string, unknown[]>;
export type Migration = (data: RawDataset) => RawDataset;

/** migrations[n] : v(n) → v(n+1). Aucune pour l'instant : v1 est la première version publiée. */
export const MIGRATIONS: Record<number, Migration> = {};

export class MigrationError extends Error {}

export function migrateDataset(data: RawDataset, fromVersion: number, to = CURRENT_SCHEMA_VERSION, migrations = MIGRATIONS): RawDataset {
  if (!Number.isInteger(fromVersion) || fromVersion < 1) throw new MigrationError(`version de schéma invalide : ${fromVersion}`);
  if (fromVersion > to) throw new MigrationError(`ce fichier vient d'une version plus récente de LIFE OS (schéma ${fromVersion}, cette app gère jusqu'à ${to}). Mets l'app à jour avant d'importer.`);
  let out = data;
  for (let v = fromVersion; v < to; v++) {
    const m = migrations[v];
    if (!m) throw new MigrationError(`migration manquante ${v} → ${v + 1}`);
    out = m(structuredClone(out));
  }
  return out;
}
