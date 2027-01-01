/**
 * Déclencheurs de la sauvegarde automatique : UNIQUEMENT quand l'app est ouverte et active (CONCEPTION.md §5.2).
 * Lancement et retour au premier plan (si dernière réussite > 24 h), et après 50 modifications (≥ 2 min d'écart).
 * Aucune tentative à la fermeture ni en arrière-plan.
 */
import { useEffect, useRef } from 'react';
import { autoBackupDue } from '../domain/backupState';
import { isAutoBackupSupported, runAutoBackup } from '../data/backup/autoBackup';
import type { Settings } from '../domain/schemas/system';
import { useData } from './data';

export function useAutoBackupTriggers(settings: Settings | undefined) {
  const { db } = useData();
  const lastAttempt = useRef<number | null>(null);
  const running = useRef(false);
  const state = settings?.backup;

  const attempt = async (trigger: 'launch' | 'foreground' | 'changes') => {
    if (!state || running.current || !isAutoBackupSupported()) return;
    if (!autoBackupDue(state, Date.now(), { trigger, lastAttemptMs: lastAttempt.current })) return;
    running.current = true;
    lastAttempt.current = Date.now();
    try { await runAutoBackup(db); } finally { running.current = false; }
  };

  const launched = useRef(false);
  useEffect(() => {
    if (!state || launched.current) return;
    launched.current = true;
    void attempt('launch');
  });
  useEffect(() => {
    const onVis = () => { if (document.visibilityState === 'visible') void attempt('foreground'); };
    document.addEventListener('visibilitychange', onVis);
    return () => document.removeEventListener('visibilitychange', onVis);
  });
  useEffect(() => { void attempt('changes'); }, [state?.changesSinceConfirmed]); // eslint-disable-line react-hooks/exhaustive-deps
}
