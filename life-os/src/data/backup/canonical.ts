/** Sérialisation canonique et empreinte SHA-256 (CONCEPTION.md §5.3). */
import { TABLE_NAMES } from '../../domain/registry';

export const EXPORT_TABLES = [...TABLE_NAMES, 'settings', 'meta'] as const;
export type ExportTable = (typeof EXPORT_TABLES)[number];
export type ExportData = Record<ExportTable, Record<string, unknown>[]>;

function sortKeys(v: unknown): unknown {
  if (Array.isArray(v)) return v.map(sortKeys);
  if (v && typeof v === 'object') {
    const o = v as Record<string, unknown>;
    return Object.fromEntries(Object.keys(o).sort().filter(k => o[k] !== undefined).map(k => [k, sortKeys(o[k])]));
  }
  return v;
}

/** Tables dans un ordre fixe, enregistrements triés par id, clés triées : même données ⇒ même texte. */
export function canonicalize(data: Partial<Record<string, unknown[]>>): string {
  const out: Record<string, unknown[]> = {};
  for (const t of EXPORT_TABLES) {
    const rows = [...((data[t] ?? []) as Record<string, unknown>[])];
    rows.sort((a, b) => (String(a.id) < String(b.id) ? -1 : String(a.id) > String(b.id) ? 1 : 0));
    out[t] = rows.map(sortKeys) as unknown[];
  }
  const extra = Object.keys(data).filter(k => !(EXPORT_TABLES as readonly string[]).includes(k));
  if (extra.length) throw new Error(`tables inconnues : ${extra.join(', ')}`);
  return JSON.stringify(out);
}

export async function sha256Hex(text: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
}
