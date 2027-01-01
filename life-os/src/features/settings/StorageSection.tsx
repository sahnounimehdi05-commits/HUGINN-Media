import { useEffect, useState } from 'react';
import { useData } from '../../app/data';
import { readAll } from '../../data/backup/exportFile';
import { checkIntegrity, type Dataset, type Issue } from '../../domain/integrity';
import { TABLE_NAMES } from '../../domain/registry';
import { Button } from '../../ui/Button';
import { Banner, Meta, Section } from '../../ui/Layout';
import { formatBytes, plural } from '../../ui/format';

/** État du stockage du navigateur : dit la vérité, y compris quand l'information n'est pas disponible. */
export function StorageSection() {
  const [persisted, setPersisted] = useState<boolean | null>(null);
  const [estimate, setEstimate] = useState<{ usage?: number; quota?: number } | null>(null);
  const [asked, setAsked] = useState<string | null>(null);
  const supported = typeof navigator !== 'undefined' && !!navigator.storage?.persisted;

  const refresh = async () => {
    if (!supported) return;
    setPersisted(await navigator.storage.persisted());
    if (navigator.storage.estimate) setEstimate(await navigator.storage.estimate());
  };
  useEffect(() => { void refresh(); }, []); // eslint-disable-line react-hooks/exhaustive-deps

  return (
    <Section title="Stockage sur cet appareil" id="stockage" description="Tes données vivent dans ce navigateur. Un stockage « durable » évite que le navigateur les efface pour libérer de la place. Ce n'est pas une sauvegarde.">
      {!supported ? (
        <p className="text-ink-soft">Ce navigateur ne donne pas d'information sur son stockage.</p>
      ) : (
        <>
          <dl>
            <Meta label="Stockage durable">{persisted === null ? '…' : persisted ? 'Oui' : 'Non'}</Meta>
            {estimate?.usage !== undefined && <Meta label="Espace utilisé par LIFE OS">{formatBytes(estimate.usage)}</Meta>}
          </dl>
          {persisted === false && (
            <div className="mt-4 flex flex-wrap items-center gap-3">
              <Button onClick={async () => {
                const ok = await navigator.storage.persist();
                setAsked(ok ? 'Le navigateur a accepté : le stockage est durable.' : 'Le navigateur a refusé pour l\'instant. Installer l\'app sur l\'écran d\'accueil aide souvent ; les sauvegardes restent indispensables.');
                void refresh();
              }}>Demander un stockage durable</Button>
              {asked && <p role="status" className="text-sm text-ink-soft">{asked}</p>}
            </div>
          )}
        </>
      )}
    </Section>
  );
}

/** « Vérifier mes données » : contrôle d'intégrité complet, en lecture seule (§4.7). */
export function DataCheckSection() {
  const { db } = useData();
  const [result, setResult] = useState<{ issues: Issue[]; total: number } | null>(null);
  const [busy, setBusy] = useState(false);
  return (
    <Section title="Vérifier mes données" id="verifier" description="Contrôle la cohérence de tout ce qui est enregistré. Ne modifie rien.">
      <Button disabled={busy} onClick={async () => {
        setBusy(true);
        try {
          const all = await readAll(db);
          setResult({ issues: checkIntegrity(all as unknown as Dataset, { maxIssues: 50 }), total: TABLE_NAMES.reduce((n, t) => n + all[t].length, 0) });
        } finally { setBusy(false); }
      }}>Lancer la vérification</Button>
      {result && (
        <div className="mt-4">
          {result.issues.length === 0 ? (
            <Banner tone="ok">Tout est cohérent ({plural(result.total, 'enregistrement vérifié', 'enregistrements vérifiés')}).</Banner>
          ) : (
            <Banner tone="warn">
              <p>{plural(result.issues.length, 'problème trouvé', 'problèmes trouvés')} :</p>
              <ul className="mt-2 list-disc pl-5 text-sm">{result.issues.map((i, k) => <li key={k}>{i.table} : {i.message}</li>)}</ul>
            </Banner>
          )}
        </div>
      )}
    </Section>
  );
}
