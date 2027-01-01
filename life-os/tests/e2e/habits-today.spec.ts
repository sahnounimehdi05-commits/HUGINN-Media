import { expect, test, type Page } from '@playwright/test';

async function createHabit(page: Page, name: string, opts: { quantity?: { amount: number; unit: string } } = {}) {
  await page.goto('./#/habitudes');
  await page.getByRole('button', { name: 'Nouvelle habitude' }).click();
  const dialog = page.getByRole('dialog', { name: 'Nouvelle habitude' });
  await dialog.getByLabel('Nom').fill(name);
  if (opts.quantity) {
    await dialog.getByText('Une quantité').click();
    await dialog.getByLabel('Quantité', { exact: true }).fill(String(opts.quantity.amount));
    await dialog.getByLabel('Unité').fill(opts.quantity.unit);
  }
  await dialog.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(dialog).toBeHidden();
  await expect(page.getByRole('list', { name: 'Tes habitudes' }).getByText(name, { exact: true })).toBeVisible();
}

test('habitude oui/non : création, cochage depuis Aujourd\'hui, persistance, historique', async ({ page }) => {
  await createHabit(page, 'Marcher');
  await page.goto('./');
  await expect(page.getByText('0 habitude sur 1')).toBeVisible();
  const check = page.getByRole('checkbox', { name: /^Marcher/ });
  await check.click();
  await expect(check).toHaveAttribute('aria-checked', 'true');
  await expect(page.getByText(/1 habitude sur 1/)).toBeVisible();
  await page.reload();
  await expect(page.getByRole('checkbox', { name: /^Marcher/ })).toHaveAttribute('aria-checked', 'true');
  await page.getByRole('list', { name: 'Habitudes du jour' }).getByRole('link', { name: 'Marcher' }).click();
  await expect(page.getByRole('heading', { level: 1, name: 'Marcher' })).toBeVisible();
  await expect(page.getByText('Total de jours réussis').locator('..')).toContainText('1');
  // Journée au repos : neutre, elle ne compte plus comme attendue.
  await page.getByRole('button', { name: 'Journée au repos aujourd\'hui' }).click();
  await expect(page.getByRole('button', { name: 'Annuler le repos d\'aujourd\'hui' })).toBeVisible();
  await page.goto('./');
  await expect(page.getByText('Aucune habitude attendue aujourd\'hui.')).toBeVisible();
});

test('habitude en quantité : partielle puis faite', async ({ page }) => {
  await createHabit(page, 'Boire', { quantity: { amount: 3, unit: 'verres' } });
  await page.goto('./');
  const plus = page.getByRole('button', { name: 'Ajouter 1 verres' });
  await plus.click();
  await expect(page.getByText('1 / 3 verres')).toBeVisible();
  await expect(page.getByText('0 habitude sur 1')).toBeVisible();
  await plus.click();
  await plus.click();
  await expect(page.getByText('3 / 3 verres')).toBeVisible();
  await expect(page.getByText(/1 habitude sur 1/)).toBeVisible();
  await page.getByRole('button', { name: 'Retirer 1 verres' }).click();
  await expect(page.getByText('2 / 3 verres')).toBeVisible();
});

test('changer la fréquence crée une version datée ; archiver retire l\'habitude du jour', async ({ page }) => {
  await createHabit(page, 'Lire');
  await page.getByRole('link', { name: 'Lire' }).click();
  await page.getByRole('button', { name: 'Modifier' }).click();
  const dialog = page.getByRole('dialog', { name: 'Modifier l\'habitude' });
  await dialog.getByText('X par semaine').click();
  await expect(dialog.getByLabel('Nouvelle fréquence à partir du')).toBeVisible();
  await dialog.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(page.getByText('3 fois par semaine').first()).toBeVisible();
  await expect(page.getByRole('region', { name: 'Fréquences successives' }).getByRole('listitem')).toHaveCount(1); // même jour : remplace
  await page.getByRole('button', { name: 'Archiver' }).click();
  await expect(page.getByText(/Archivée/)).toBeVisible();
  await page.goto('./');
  await expect(page.getByText('Aucune habitude pour l\'instant.')).toBeVisible();
});

test('tâches : ajout rapide, cochage, reste d\'hier jamais déplacé en silence, report en un geste', async ({ page }) => {
  await page.goto('./');
  await page.getByLabel('Ajouter une tâche pour aujourd\'hui').fill('Appeler la banque');
  await page.keyboard.press('Enter');
  const list = page.getByRole('list', { name: 'Tâches du jour' });
  await expect(list.getByText('Appeler la banque')).toBeVisible();
  await list.getByRole('checkbox', { name: /Appeler la banque/ }).click();
  await expect(list.getByRole('checkbox', { name: /Appeler la banque/ })).toHaveAttribute('aria-checked', 'true');

  // Tâche prévue hier → « Reste d'hier ».
  await page.goto('./#/taches');
  await page.getByRole('button', { name: 'Nouvelle tâche' }).click();
  const dialog = page.getByRole('dialog', { name: 'Nouvelle tâche' });
  await dialog.getByLabel('Tâche', { exact: true }).fill('Réviser chapitre 3');
  const yesterday = await page.evaluate(() => { const d = new Date(); d.setDate(d.getDate() - 1); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; });
  await dialog.getByLabel('Prévue le').fill(yesterday);
  await dialog.getByText('Haute').click();
  await dialog.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(dialog).toBeHidden();
  await page.goto('./');
  const leftover = page.getByRole('list', { name: 'Reste d\'hier' });
  await expect(leftover.getByText('Réviser chapitre 3')).toBeVisible();
  await leftover.getByRole('button', { name: 'Actions pour Réviser chapitre 3' }).click();
  await page.getByRole('button', { name: 'Faire aujourd\'hui' }).click();
  await expect(page.getByRole('list', { name: 'Reste d\'hier' })).toHaveCount(0);
  await expect(list.getByText('Réviser chapitre 3')).toBeVisible();
  // Mise à la corbeille : confirmation en deux temps.
  await list.getByRole('button', { name: 'Actions pour Réviser chapitre 3' }).click();
  await page.getByRole('button', { name: 'Mettre à la corbeille…' }).click();
  await page.getByRole('button', { name: 'Confirmer : mettre à la corbeille' }).click();
  await expect(list.getByText('Réviser chapitre 3')).toHaveCount(0);
  await page.goto('./#/corbeille');
  await expect(page.getByText('Réviser chapitre 3')).toBeVisible();
});

test('bouton + global (et raccourci « n » sur ordinateur)', async ({ page, isMobile }) => {
  await page.goto('./#/reglages');
  if (isMobile) await page.getByRole('button', { name: 'Ajouter', exact: true }).click();
  else { await page.locator('body').click(); await page.keyboard.press('n'); }
  await page.getByRole('dialog', { name: 'Ajouter' }).getByRole('button', { name: 'Une tâche' }).click();
  const dialog = page.getByRole('dialog', { name: 'Nouvelle tâche' });
  await dialog.getByLabel('Tâche', { exact: true }).fill('Acheter du pain');
  await dialog.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(dialog).toBeHidden();
  await page.goto('./');
  await expect(page.getByRole('list', { name: 'Tâches du jour' }).getByText('Acheter du pain')).toBeVisible();
});

test('passage de minuit : la date change à l\'écran, aucune donnée n\'est modifiée', async ({ page }) => {
  await page.clock.install({ time: new Date('2027-03-10T23:59:30+01:00') });
  await page.goto('./');
  await page.getByLabel('Ajouter une tâche pour aujourd\'hui').fill('Tâche du 10');
  await page.keyboard.press('Enter');
  await expect(page.getByText('mercredi 10 mars 2027')).toBeVisible();
  await page.clock.fastForward('01:00');
  await expect(page.getByText('jeudi 11 mars 2027')).toBeVisible();
  await expect(page.getByRole('list', { name: 'Reste d\'hier' }).getByText('Tâche du 10')).toBeVisible();
});
