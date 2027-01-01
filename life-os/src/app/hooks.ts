import { useLiveQuery } from 'dexie-react-hooks';
import { useData } from './data';
import type { Settings } from '../domain/schemas/system';

/** Réglages réactifs (se mettent à jour dès qu'ils changent en base). */
export function useSettings(): Settings | undefined {
  const { db } = useData();
  return useLiveQuery(() => db.settings.get('settings'), [db]);
}
