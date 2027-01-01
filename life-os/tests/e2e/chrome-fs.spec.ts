import { expect, test } from '@playwright/test';

/**
 * Sauvegarde automatique dans le VRAI Chromium (CONCEPTION.md §5.2, §11.1).
 * Le sélecteur de dossier ne peut pas être piloté sans interface ; on utilise le système de fichiers privé
 * de l'origine (OPFS), qui expose la même API (FileSystemDirectoryHandle, createWritable) que le dossier choisi.
 * Reste à vérifier à la main : le choix d'un vrai dossier et la demande d'autorisation (docs/TESTS-IPHONE.md, partie B).
 */
test.beforeEach(async ({ page }) => { await page.goto('./'); });

test('un fichier écrit par flux n\'est visible qu\'à la fermeture du flux', async ({ page }) => {
  const r = await page.evaluate(async () => {
    const root = await navigator.storage.getDirectory();
    const fh = await root.getFileHandle('stream-test.json', { create: true });
    const w = await fh.createWritable();
    await w.write('{"a":1}');
    const before = await (await fh.getFile()).text();
    await w.close();
    const after = await (await fh.getFile()).text();
    const w2 = await fh.createWritable();
    await w2.write('partiel');
    await w2.abort();
    const afterAbort = await (await fh.getFile()).text();
    await root.removeEntry('stream-test.json');
    return { before, after, afterAbort };
  });
  expect(r).toEqual({ before: '', after: '{"a":1}', afterAbort: '{"a":1}' });
});

test('writeAutoBackup : écrit, relit, vérifie et fait la rotation dans un vrai dossier du navigateur', async ({ page }) => {
  const r = await page.evaluate(async () => {
    // Modules servis par Vite dans le navigateur (les types viennent des mêmes fichiers).
    const load = (p: string) => import(/* @vite-ignore */ p);
    const { LifeOsDB } = (await load('/src/data/db.ts')) as typeof import('../../src/data/db');
    const { Repo } = (await load('/src/data/repo.ts')) as typeof import('../../src/data/repo');
    const { ensureInitialized, applyBackupEvent } = (await load('/src/data/settings.ts')) as typeof import('../../src/data/settings');
    const { writeAutoBackup, AUTO_PREFIX } = (await load('/src/data/backup/autoBackup.ts')) as typeof import('../../src/data/backup/autoBackup');
    const { parseBackupText } = (await load('/src/data/backup/importFile.ts')) as typeof import('../../src/data/backup/importFile');
    const db = new LifeOsDB('fs-test-' + crypto.randomUUID());
    await ensureInitialized(db);
    await new Repo(db).create('areas', { name: 'Santé', colorToken: 'sage', icon: '', order: 0, archivedAt: null });
    const root = await navigator.storage.getDirectory();
    const dir = await root.getDirectoryHandle('lifeos-backups-test', { create: true });
    const hasPermissionApi = typeof (dir as unknown as { queryPermission?: unknown }).queryPermission === 'function';
    // OPFS n'a pas toujours queryPermission : l'accès y est toujours accordé.
    const handle = Object.assign(dir, hasPermissionApi ? {} : { queryPermission: async () => 'granted', requestPermission: async () => 'granted' });
    let t = Date.UTC(2027, 0, 1, 9);
    const events = [];
    for (let i = 0; i < 16; i++) { events.push(await writeAutoBackup(db, handle as never, { now: () => new Date((t += 86_400_000)) })); }
    const names: string[] = [];
    for await (const k of (dir as unknown as { keys(): AsyncIterable<string> }).keys()) names.push(k);
    const newest = names.sort().at(-1)!;
    const text = await (await (await dir.getFileHandle(newest)).getFile()).text();
    const parsed = await parseBackupText(text);
    const s = await applyBackupEvent(db, events.at(-1)!);
    await root.removeEntry('lifeos-backups-test', { recursive: true });
    db.close();
    return { ok: events.every(e => e.type === 'auto-write' && e.ok), count: names.length, prefixOk: names.every(n => n.startsWith(AUTO_PREFIX)), parsedOk: parsed.ok, areas: parsed.ok ? parsed.preview.counts.areas : -1, via: s.backup.confirmedVia, changes: s.backup.changesSinceConfirmed, hasPermissionApi };
  });
  expect(r).toMatchObject({ ok: true, count: 14, prefixOk: true, parsedOk: true, areas: 1, via: 'auto-folder', changes: 0 });
  test.info().annotations.push({ type: 'OPFS queryPermission', description: String(r.hasPermissionApi) });
});
