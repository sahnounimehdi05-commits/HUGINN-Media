/**
 * Base IndexedDB (Dexie). Les index sont déduits du registre des tables (domain/registry.ts).
 * Versions d'INDEX Dexie : chaque changement d'index ajoute un db.version(n) ci-dessous, jamais de modification
 * d'une version publiée. Les migrations de DONNÉES sont dans domain/migrations.ts.
 */
import Dexie, { type Table } from 'dexie';
import { TABLES, TABLE_NAMES, type TableName } from '../domain/registry';
import type { Meta, Settings } from '../domain/schemas/system';

export type Row = Record<string, unknown> & { id: string; createdAt: string; updatedAt: string; deletedAt: string | null; deletionId: string | null };
export interface Snapshot { id: string; createdAt: string; reason: string; schemaVersion: number; checksum: string; content: string }
export interface StoredHandle { id: 'backupFolder'; handle: unknown; name: string }

export const DB_NAME = 'lifeos';
export const DEMO_DB_NAME = 'lifeos-demo';

function storesV1(): Record<string, string> {
  const stores: Record<string, string> = {};
  for (const t of TABLE_NAMES) {
    const spec = TABLES[t];
    const idx = [...spec.indexes];
    if (spec.unique) {
      // Unicité « all » : index unique réel (inclut les lignes supprimées). « active » : index simple, vérifié par le dépôt.
      const u = spec.unique.scope === 'all' ? `&${spec.unique.index}` : spec.unique.index;
      if (!idx.includes(spec.unique.index)) idx.unshift(u);
      else idx[idx.indexOf(spec.unique.index)] = u;
    }
    stores[t] = ['id', ...idx, 'updatedAt'].join(', ');
  }
  stores.settings = 'id';
  stores.meta = 'id';
  stores.snapshots = 'id, createdAt';
  stores.handles = 'id';
  return stores;
}

export class LifeOsDB extends Dexie {
  settings!: Table<Settings, string>;
  meta!: Table<Meta, string>;
  snapshots!: Table<Snapshot, string>;
  handles!: Table<StoredHandle, string>;

  constructor(name = DB_NAME) {
    super(name);
    this.version(1).stores(storesV1());
  }
  rows(t: TableName): Table<Row, string> {
    return this.table(t) as Table<Row, string>;
  }
}

export const INDEX_STORES_V1 = storesV1;
