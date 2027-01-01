/**
 * Ouverture de la base locale et accès au dépôt. En cas d'échec (navigation privée, stockage bloqué),
 * l'app l'annonce au lieu de fonctionner « à vide » (aucune donnée perdue en silence).
 */
import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { LifeOsDB } from '../data/db';
import { Repo } from '../data/repo';
import { ensureInitialized } from '../data/settings';

interface DataCtx { db: LifeOsDB; repo: Repo }
const Ctx = createContext<DataCtx | null>(null);

export function DataProvider({ children, dbName }: { children: ReactNode; dbName?: string }) {
  const [state, setState] = useState<{ ctx?: DataCtx; error?: string }>({});
  useEffect(() => {
    const db = new LifeOsDB(dbName);
    ensureInitialized(db)
      .then(() => setState({ ctx: { db, repo: new Repo(db) } }))
      .catch((e: unknown) => setState({ error: e instanceof Error ? e.message : String(e) }));
    return () => db.close();
  }, [dbName]);
  if (state.error) {
    return (
      <main className="mx-auto max-w-xl px-6 py-16">
        <h1 className="text-3xl">Le stockage local est indisponible</h1>
        <p className="mt-4 text-ink-soft">LIFE OS enregistre tes données dans ce navigateur, et il n'a pas pu ouvrir sa base. C'est souvent le cas en navigation privée ou si le stockage des sites est bloqué.</p>
        <p className="mt-4 text-sm text-ink-soft">Détail technique : {state.error}</p>
      </main>
    );
  }
  if (!state.ctx) return <p className="sr-only" role="status">Ouverture de tes données…</p>;
  return <Ctx.Provider value={state.ctx}>{children}</Ctx.Provider>;
}

export function useData(): DataCtx {
  const c = useContext(Ctx);
  if (!c) throw new Error('useData hors de DataProvider');
  return c;
}
