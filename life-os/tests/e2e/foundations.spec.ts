import { expect, test, type Page } from '@playwright/test';
import { readFile } from 'node:fs/promises';

/** Toute requête hors de l'origine de l'app est une fuite : LIFE OS ne contacte aucun service externe. */
function trackExternal(page: Page) {
  const external: string[] = [];
  page.on('request', r => { const u = new URL(r.url()); if (!['127.0.0.1:4173'].includes(u.host) && !u.protocol.startsWith('data') && !u.protocol.startsWith('blob')) external.push(r.url()); });
  return external;
}
function trackErrors(page: Page) {
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  return errors;
}
/** Fichier passé en mémoire : setInputFiles ignore silencieusement un chemin contenant des accents. */
const asFile = (name: string, text: string) => ({ name, mimeType: 'application/json', buffer: Buffer.from(text, 'utf8') });
const gotoSettings = async (page: Page) => { await page.goto('./#/reglages'); await expect(page.getByRole('heading', { level: 1, name: 'Réglages' })).toBeVisible(); };
async function addArea(page: Page, name: string) {
  await page.getByLabel('Nouveau domaine').fill(name);
  await page.getByRole('button', { name: 'Ajouter le domaine' }).click();
  await expect(page.getByRole('list', { name: 'Tes domaines' }).getByText(name, { exact: true })).toBeVisible();
}

test('accueil : date, aucune requête externe, aucune erreur, polices auto-hébergées appliquées', async ({ page }) => {
  const external = trackExternal(page);
  const errors = trackErrors(page);
  await page.goto('./');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(/^Bon(jour|soir)$/);
  await expect(page.getByText('Aucune habitude pour l\'instant.')).toBeVisible();
  const fonts = await page.evaluate(async () => { await document.fonts.ready; return { serif: document.fonts.check('32px Fraunces', 'Bonjour'), sans: document.fonts.check('16px Figtree', 'Bonjour'), h1: getComputedStyle(document.querySelector('h1')!).fontFamily }; });
  expect(fonts.serif && fonts.sans).toBe(true);
  expect(fonts.h1).toContain('Fraunces');
  const csp = await page.locator('meta[http-equiv="Content-Security-Policy"]').getAttribute('content');
  expect(csp).toContain("default-src 'self'");
  expect(external).toEqual([]);
  expect(errors).toEqual([]);
});

test('modules à venir : affichés mais non cliquables', async ({ page, isMobile }) => {
  await page.goto(isMobile ? './#/plus' : './');
  const goals = page.locator('[aria-disabled="true"]', { hasText: 'Santé' }).filter({ visible: true }).first();
  await expect(goals).toBeVisible();
  expect(await goals.evaluate(el => el.tagName)).toBe('SPAN');
});

test('réglages et domaines persistent après rechargement ; doublon refusé', async ({ page }) => {
  await gotoSettings(page);
  await page.getByLabel('Prénom (facultatif)').fill('Camille');
  await page.getByLabel('Prénom (facultatif)').blur();
  await page.getByLabel('Thème').selectOption('soir');
  await addArea(page, 'Études — DCG');
  await page.getByLabel('Nouveau domaine').fill('études — dcg');
  await page.getByRole('button', { name: 'Ajouter le domaine' }).click();
  await expect(page.getByText(/existe déjà/)).toBeVisible();
  await page.reload();
  await expect(page.getByLabel('Prénom (facultatif)')).toHaveValue('Camille');
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'soir');
  await expect(page.getByRole('list', { name: 'Tes domaines' }).getByText('Études — DCG')).toBeVisible();
  await page.goto('./');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(/, Camille$/);
  await expect(page.getByText(/sauvegardées nulle part/)).toBeVisible(); // rappel : des modifications non sauvegardées existent
});

test('corbeille : suppression confirmée, restauration, suppression définitive avec mot de confirmation', async ({ page }) => {
  await gotoSettings(page);
  await addArea(page, 'Finances');
  const list = page.getByRole('list', { name: 'Tes domaines' });
  await list.getByRole('listitem').filter({ hasText: 'Finances' }).getByRole('button', { name: 'Supprimer' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Mettre à la corbeille' }).click();
  await expect(page.getByText('Aucun domaine pour l\'instant.')).toBeVisible();
  await page.goto('./#/corbeille');
  await page.getByRole('button', { name: 'Restaurer' }).click();
  await expect(page.getByText('La corbeille est vide.')).toBeVisible();
  await gotoSettings(page);
  await expect(list.getByText('Finances')).toBeVisible();
  await list.getByRole('listitem').filter({ hasText: 'Finances' }).getByRole('button', { name: 'Supprimer' }).click();
  await page.getByRole('dialog').getByRole('button', { name: 'Mettre à la corbeille' }).click();
  await page.goto('./#/corbeille');
  await page.getByRole('button', { name: 'Supprimer définitivement' }).click();
  const dialog = page.getByRole('dialog');
  const confirm = dialog.getByRole('button', { name: 'Supprimer définitivement' });
  await expect(confirm).toBeDisabled();
  await dialog.getByRole('textbox').fill('supprimer');
  await confirm.click();
  await expect(page.getByText('La corbeille est vide.')).toBeVisible();
});

test('sauvegarde : export vérifié, confirmation, import d\'un fichier corrompu refusé, import valide et retour arrière', async ({ page }, info) => {
  const errors = trackErrors(page);
  await gotoSettings(page);
  await addArea(page, 'Santé');
  const [download] = await Promise.all([page.waitForEvent('download'), page.getByRole('button', { name: 'Exporter mes données' }).click()]);
  expect(download.suggestedFilename()).toMatch(/^life-os-\d{4}-\d{2}-\d{2}-\d{4}\.json$/);
  const path = info.outputPath('export.json');
  await download.saveAs(path);
  const text = await readFile(path, 'utf8');
  expect(JSON.parse(text)).toMatchObject({ format: 'life-os-export', schemaVersion: 1, counts: { areas: 1 } });
  await page.getByRole('button', { name: 'Oui, il est enregistré' }).click();
  await expect(page.getByText('Sauvegarde confirmée.')).toBeVisible();
  await page.goto('./');
  await expect(page.getByText(/sauvegardées nulle part|Dernière sauvegarde/)).toHaveCount(0);

  // Fichier modifié à la main : empreinte incorrecte, base inchangée.
  await gotoSettings(page);
  await page.locator('input[type=file]').setInputFiles(asFile('tampered.json', text.replace('"Santé"', '"Sante"')));
  await expect(page.getByRole('dialog', { name: 'Ce fichier ne peut pas être importé' })).toBeVisible();
  await expect(page.getByText(/empreinte/)).toBeVisible();
  await page.getByRole('button', { name: 'Fermer', exact: true }).last().click();

  // Nouvelle donnée, puis import de l'ancien fichier : elle disparaît ; le retour arrière la ramène.
  await addArea(page, 'Sport');
  await page.locator('input[type=file]').setInputFiles(asFile('export.json', text));
  await expect(page.getByRole('dialog', { name: 'Sauvegarde valide' })).toBeVisible();
  await page.getByRole('button', { name: 'Remplacer mes données…' }).click();
  await page.getByRole('dialog').getByRole('textbox').fill('remplacer');
  await page.getByRole('dialog').getByRole('button', { name: 'Remplacer', exact: true }).click();
  await expect(page.getByText(/Données importées et vérifiées/)).toBeVisible();
  const list = page.getByRole('list', { name: 'Tes domaines' });
  await expect(list.getByText('Sport')).toHaveCount(0);
  await expect(list.getByText('Santé')).toBeVisible();
  await page.getByRole('button', { name: 'Revenir à l\'état d\'avant' }).click();
  await expect(page.getByText(/Retour à l'état d'avant/)).toBeVisible();
  await expect(list.getByText('Sport')).toBeVisible();
  expect(errors).toEqual([]);
});

test('hors ligne : l\'app se recharge sans réseau et garde les données', async ({ page, context }) => {
  await gotoSettings(page);
  await addArea(page, 'Maison');
  await page.evaluate(async () => { await navigator.serviceWorker.ready; });
  await page.reload(); // la page est désormais contrôlée par le Service Worker
  await expect.poll(() => page.evaluate(() => !!navigator.serviceWorker.controller)).toBe(true);
  await context.setOffline(true);
  await page.reload();
  await expect(page.getByRole('heading', { level: 1, name: 'Réglages' })).toBeVisible();
  await expect(page.getByRole('list', { name: 'Tes domaines' }).getByText('Maison')).toBeVisible();
  expect(await page.evaluate(async () => { await document.fonts.ready; return document.fonts.check('32px Fraunces', 'Réglages'); })).toBe(true);
  await context.setOffline(false);
});

for (const route of ['', '#/reglages', '#/corbeille', '#/plus', '#/habitudes', '#/taches', '#/objectifs', '#/calendrier', '#/calendrier?vue=mois', '#/calendrier?vue=jour']) {
  test(`pas de défilement horizontal : /${route}`, async ({ page }) => {
    await page.goto('./' + route);
    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow).toBeLessThanOrEqual(0);
  });
}
