import { useRef, useState } from 'react';
import { useData } from '../../app/data';
import { buildExportFile } from '../../data/backup/exportFile';
import { MAX_IMPORT_BYTES, applyImport, parseBackupText, type ParseResult } from '../../data/backup/importFile';
import { restoreSnapshot } from '../../data/backup/snapshots';
import { chooseBackupFolder, disableAutoBackup, isAutoBackupSupported, runAutoBackup, storedFolder } from '../../data/backup/autoBackup';
import { applyBackupEvent } from '../../data/settings';
import { TABLES, TABLE_NAMES } from '../../domain/registry';
import type { Settings } from '../../domain/schemas/system';
import { Button } from '../../ui/Button';
import { ConfirmDialog } from '../../ui/ConfirmDialog';
import { Sheet } from '../../ui/Dialog';
import { Banner, Meta, Section } from '../../ui/Layout';
import { formatInstant, plural } from '../../ui/format';

type Msg = { tone: 'ok' | 'warn'; text: string; undoSnapshot?: string } | null;

const AUTO_ERRORS: Record<string, string> = {
  'permission-denied': 'l\'accès au dossier a été refusé',
  'permission-expired': 'le navigateur demande à nouveau l\'autorisation d\'accès au dossier',
  'write-interrupted': 'l\'écriture du fichier a été interrompue',
  'verify-failed': 'le fichier écrit n\'a pas pu être relu correctement',
  'io-error': 'erreur d\'accès au dossier',
};

/** Partage (mobile) ou téléchargement du fichier. Renvoie false si l'utilisateur a annulé le partage. */
async function deliverFile(text: string, fileName: string): Promise<boolean> {
  const file = new File([text], fileName, { type: 'application/json' });
  const nav = navigator as Navigator & { canShare?: (d: ShareData) => boolean };
  const touch = window.matchMedia('(pointer: coarse)').matches;
  if (touch && nav.share && nav.canShare?.({ files: [file] })) {
    try { await nav.share({ files: [file], title: fileName }); return true; }
    catch (e) { if ((e as Error).name === 'AbortError') return false; }
  }
  const url = URL.createObjectURL(file);
  const a = Object.assign(document.createElement('a'), { href: url, download: fileName });
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 30_000);
  return true;
}

export function BackupSection({ settings }: { settings: Settings }) {
  const { db } = useData();
  const b = settings.backup;
  const [msg, setMsg] = useState<Msg>(null);
  const [busy, setBusy] = useState(false);
  const [askConfirm, setAskConfirm] = useState<string | null>(null);
  const [parsed, setParsed] = useState<{ fileName: string; text: string; result: ParseResult } | null>(null);
  const [confirmImport, setConfirmImport] = useState(false);
  const input = useRef<HTMLInputElement>(null);

  const doExport = async () => {
    setBusy(true); setMsg(null);
    try {
      const { text, fileName } = await buildExportFile(db);
      const check = await parseBackupText(text); // relecture du fichier produit avant de le proposer
      if (!check.ok) { setMsg({ tone: 'warn', text: `Le fichier produit n'a pas passé la vérification : ${check.error}` }); return; }
      if (!(await deliverFile(text, fileName))) { setMsg({ tone: 'warn', text: 'Partage annulé : aucun fichier n\'a été enregistré.' }); return; }
      await applyBackupEvent(db, { type: 'export-generated', verified: true, at: new Date().toISOString() });
      setAskConfirm(fileName);
    } catch (e) { setMsg({ tone: 'warn', text: `Export impossible : ${(e as Error).message}` }); }
    finally { setBusy(false); }
  };

  const onFile = async (f: File | undefined) => {
    if (!f) return;
    setMsg(null);
    if (f.size > MAX_IMPORT_BYTES) { setParsed({ fileName: f.name, text: '', result: { ok: false, error: 'Fichier trop volumineux (plus de 50 Mo).' } }); return; }
    const text = await f.text();
    setParsed({ fileName: f.name, text, result: await parseBackupText(text) });
  };

  const doImport = async () => {
    if (!parsed?.result.ok) return;
    const res = await applyImport(db, parsed.result.data);
    setParsed(null);
    setMsg(res.ok
      ? { tone: 'ok', text: 'Données importées et vérifiées. L\'état précédent est conservé : tu peux revenir en arrière.', undoSnapshot: res.snapshotId }
      : { tone: 'warn', text: res.error, undoSnapshot: res.snapshotId ?? undefined });
  };

  const autoSupported = isAutoBackupSupported();
  const autoNow = async () => {
    setBusy(true); setMsg(null);
    try {
      const dir = await storedFolder(db);
      if (dir && (await dir.queryPermission({ mode: 'readwrite' })) !== 'granted') await dir.requestPermission({ mode: 'readwrite' });
      const ev = await runAutoBackup(db);
      if (ev?.type === 'auto-write') setMsg(ev.ok ? { tone: 'ok', text: 'Copie enregistrée et vérifiée dans le dossier.' } : { tone: 'warn', text: `Échec : ${AUTO_ERRORS[ev.error]}.` });
    } finally { setBusy(false); }
  };

  return (
    <Section title="Sauvegarde" id="sauvegarde" description="Tes données ne quittent jamais cet appareil. Pour ne pas les perdre (téléphone changé, navigateur vidé), garde régulièrement un fichier de sauvegarde ailleurs : dans Fichiers, iCloud Drive, un disque…">
      <dl className="mb-6">
        <Meta label="Dernière sauvegarde confirmée">{b.lastBackupConfirmedAt ? `${formatInstant(b.lastBackupConfirmedAt)}${b.confirmedVia === 'auto-folder' ? ' (automatique)' : ''}` : 'Aucune'}</Meta>
        <Meta label="Modifications depuis">{b.changesSinceConfirmed}</Meta>
        {b.lastExportGeneratedAt && (!b.lastBackupConfirmedAt || b.lastExportGeneratedAt > b.lastBackupConfirmedAt) && <Meta label="Dernier fichier généré">{formatInstant(b.lastExportGeneratedAt)}</Meta>}
      </dl>
      {msg && (
        <div className="mb-6">
          <Banner tone={msg.tone} action={msg.undoSnapshot && (
            <Button size="sm" onClick={async () => {
              const r = await restoreSnapshot(db, msg.undoSnapshot!);
              setMsg(r.ok ? { tone: 'ok', text: 'Retour à l\'état d\'avant l\'import effectué.' } : { tone: 'warn', text: r.error });
            }}>Revenir à l'état d'avant</Button>
          )}>{msg.text}</Banner>
        </div>
      )}
      <div className="flex flex-wrap gap-3">
        <Button variant="primary" disabled={busy} onClick={doExport}>Exporter mes données</Button>
        <Button disabled={busy} onClick={() => input.current?.click()}>Importer une sauvegarde…</Button>
        <input ref={input} type="file" accept="application/json,.json" className="sr-only" tabIndex={-1} aria-hidden
          onChange={e => { void onFile(e.target.files?.[0]); e.target.value = ''; }} />
      </div>

      <h3 className="mt-10 font-sans text-[17px] font-medium">Sauvegarde automatique dans un dossier</h3>
      {!autoSupported ? (
        <p className="mt-2 max-w-[62ch] text-ink-soft">Ce navigateur ne permet pas d'écrire dans un dossier (c'est le cas de Safari, de Firefox et de tous les navigateurs sur iPhone). Utilise l'export ci-dessus.</p>
      ) : (
        <div className="mt-2 max-w-[62ch] space-y-3 text-ink-soft">
          <p>Quand l'app est ouverte, une copie est écrite au lancement (si la dernière date de plus de 24 h) et toutes les 50 modifications. Les 14 dernières copies sont gardées. Rien n'est écrit quand l'app est fermée.</p>
          {b.auto.enabled ? (
            <>
              <dl className="text-ink">
                <Meta label="Dossier">{b.auto.folderName ?? '—'}</Meta>
                <Meta label="Dernière copie réussie">{formatInstant(b.auto.lastSuccessAt)}</Meta>
                {b.auto.lastError && <Meta label="Dernier problème">{AUTO_ERRORS[b.auto.lastError]}</Meta>}
              </dl>
              <div className="flex flex-wrap gap-3">
                <Button disabled={busy} onClick={autoNow}>{b.auto.status === 'needs-permission' ? 'Autoriser et sauvegarder' : 'Sauvegarder maintenant'}</Button>
                <Button variant="quiet" onClick={() => disableAutoBackup(db)}>Arrêter</Button>
              </div>
            </>
          ) : (
            <Button onClick={async () => {
              try { await chooseBackupFolder(db); await autoNow(); }
              catch (e) { if ((e as Error).name !== 'AbortError') setMsg({ tone: 'warn', text: `Dossier non configuré : ${(e as Error).message}` }); }
            }}>Choisir un dossier</Button>
          )}
        </div>
      )}

      {/* Confirmation explicite : seul l'utilisateur sait si le fichier a été conservé (§5.1). */}
      <Sheet open={!!askConfirm} onOpenChange={o => { if (!o) setAskConfirm(null); }} title="As-tu bien enregistré le fichier ?"
        description={<>« {askConfirm} » a été préparé et vérifié. Confirme seulement si tu le vois dans tes fichiers (Téléchargements, Fichiers, iCloud Drive…).</>}
        footer={<>
          <Button variant="quiet" onClick={() => setAskConfirm(null)}>Pas encore</Button>
          <Button variant="primary" onClick={async () => {
            await applyBackupEvent(db, { type: 'user-confirmed-saved', at: new Date().toISOString() });
            setAskConfirm(null); setMsg({ tone: 'ok', text: 'Sauvegarde confirmée.' });
          }}>Oui, il est enregistré</Button>
        </>}
      />

      {/* Résultat de l'analyse d'un fichier à importer. */}
      <Sheet open={!!parsed && !confirmImport} onOpenChange={o => { if (!o) setParsed(null); }}
        title={parsed?.result.ok ? 'Sauvegarde valide' : 'Ce fichier ne peut pas être importé'}
        description={parsed?.fileName}
        footer={parsed?.result.ok ? <>
          <Button variant="quiet" onClick={() => setParsed(null)}>Annuler</Button>
          <Button variant="danger" onClick={() => setConfirmImport(true)}>Remplacer mes données…</Button>
        </> : <>
          {parsed && !parsed.result.ok && /empreinte/.test(parsed.result.error) && (
            <Button variant="quiet" onClick={async () => setParsed({ ...parsed, result: await parseBackupText(parsed.text, { allowChecksumMismatch: true }) })}>Analyser malgré tout</Button>
          )}
          <Button onClick={() => setParsed(null)}>Fermer</Button>
        </>}
      >
        {parsed && (parsed.result.ok ? (
          <div className="space-y-4">
            {!parsed.result.preview.checksumOk && <Banner tone="warn">L'empreinte ne correspond pas : le fichier a été modifié depuis son export. Son contenu est néanmoins entièrement valide.</Banner>}
            <dl>
              <Meta label="Exporté le">{formatInstant(parsed.result.preview.exportedAt)}</Meta>
              {parsed.result.preview.migratedFrom && <Meta label="Format">mis à jour depuis la version {parsed.result.preview.migratedFrom}</Meta>}
              {TABLE_NAMES.filter(t => parsed.result.ok && parsed.result.preview.counts[t]).map(t => (
                <Meta key={t} label={TABLES[t].label}>{parsed.result.ok ? parsed.result.preview.counts[t] : 0}</Meta>
              ))}
              <Meta label="Total">{plural(parsed.result.preview.total, 'enregistrement', 'enregistrements')}</Meta>
            </dl>
          </div>
        ) : (
          <div className="space-y-3">
            <p className="text-ink">{parsed.result.error}</p>
            {parsed.result.details && <ul className="list-disc pl-5 text-sm text-ink-soft">{parsed.result.details.map((d, i) => <li key={i}>{d}</li>)}</ul>}
            <p className="text-sm text-ink-soft">Tes données actuelles n'ont pas été modifiées.</p>
          </div>
        ))}
      </Sheet>

      <ConfirmDialog open={confirmImport} onOpenChange={o => { setConfirmImport(o); }} danger typeToConfirm="remplacer"
        title="Remplacer toutes tes données ?"
        description="Tout ce qui est sur cet appareil sera remplacé par le contenu du fichier. Un instantané de l'état actuel est gardé pour pouvoir revenir en arrière."
        confirmLabel="Remplacer" onConfirm={doImport} />
    </Section>
  );
}
