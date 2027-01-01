import { expect, test, type Page } from '@playwright/test';

/** Date locale (fuseau du navigateur de test : Europe/Paris) décalée de n jours. */
async function dayOffset(page: Page, n: number) {
  return page.evaluate(k => { const d = new Date(); d.setDate(d.getDate() + k); return d.toLocaleDateString('sv-SE'); }, n);
}

async function createGoal(page: Page, title: string, setup?: (d: ReturnType<Page['getByRole']>) => Promise<void>) {
  await page.goto('./#/objectifs');
  await page.getByRole('button', { name: 'Nouvel objectif' }).click();
  const d = page.getByRole('dialog', { name: 'Nouvel objectif' });
  await d.getByLabel('Objectif', { exact: true }).fill(title);
  if (setup) await setup(d);
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(d).toBeHidden();
  await page.getByRole('link', { name: new RegExp(title) }).click();
  await expect(page.getByRole('heading', { level: 1, name: title })).toBeVisible();
}

test('DCG : UE avec épreuve, échéance sur Aujourd\'hui, réussite proposée puis validée', async ({ page }) => {
  await page.goto('./');
  const due = await dayOffset(page, 10);
  await createGoal(page, 'Obtenir le DCG');
  await expect(page.getByText('Aucune étape pour l\'instant').first()).toBeVisible();

  await page.getByRole('button', { name: 'Ajouter une étape' }).click();
  let d = page.getByRole('dialog', { name: 'Nouvelle étape' });
  await d.getByLabel('Étape', { exact: true }).fill('UE 1 — Droit');
  await d.getByText('Validée par un examen').click();
  await d.getByLabel('Date de l\'épreuve (échéance)').fill(due);
  await d.getByRole('button', { name: 'Ajouter une tentative' }).click();
  await d.getByLabel('Session').fill('Session de mai');
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(d).toBeHidden();
  const steps = page.getByRole('list', { name: 'Étapes de l\'objectif' });
  await expect(steps).toContainText('Épreuve prévue');
  await expect(steps).toContainText('dans 10 jours');
  await expect(page.getByText('0 étape sur 1')).toBeVisible();

  // Aujourd'hui : section Échéances et objectif actif.
  await page.goto('./');
  await expect(page.getByRole('list', { name: 'Échéances à venir' })).toContainText('UE 1 — Droit');
  await expect(page.getByRole('list', { name: 'Échéances à venir' })).toContainText('dans 10 jours');
  await expect(page.getByRole('list', { name: 'Objectifs actifs' })).toContainText('Obtenir le DCG');

  // Réussite : l'app PROPOSE de valider, rien n'est automatique.
  await page.getByRole('list', { name: 'Objectifs actifs' }).getByRole('link').click();
  await steps.getByRole('button', { name: /UE 1 — Droit/ }).click();
  d = page.getByRole('dialog', { name: 'Modifier l\'étape' });
  await d.getByLabel('Résultat').selectOption('passed');
  await d.getByLabel('Note', { exact: true }).fill('14.5');
  await d.getByLabel('Sur').fill('20');
  await expect(d.getByLabel('Étape validée')).not.toBeChecked();
  await d.getByRole('button', { name: 'Marquer comme validée' }).click();
  await expect(d.getByLabel('Étape validée')).toBeChecked();
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(steps).toContainText('Validée');
  await expect(steps).toContainText('Session de mai : Réussie — 14,5 / 20');
  await expect(page.getByText('1 étape sur 1')).toBeVisible();
  await expect(page.getByText('La cible est atteinte. Veux-tu clore cet objectif ?')).toBeVisible();
  // Étape validée : plus d'échéance sur Aujourd'hui.
  await page.goto('./');
  await expect(page.getByRole('list', { name: 'Échéances à venir' })).toHaveCount(0);
});

test('objectif mesurable qui descend : texte juste, révision tracée, clôture « libéré »', async ({ page }) => {
  await createGoal(page, 'Poids de forme', async d => {
    await d.getByText('Par une mesure').click();
    await d.getByLabel('Point de départ').fill('96');
    await d.getByLabel('Cible').fill('78');
    await d.getByLabel('Unité').fill('kg');
  });
  await expect(page.getByText('Pas encore de mesure').first()).toBeVisible();
  await page.getByLabel('Valeur (kg)').fill('90');
  await page.getByRole('button', { name: 'Enregistrer la mesure' }).click();
  await expect(page.getByText('6 kg de chemin fait sur 18')).toBeVisible();
  await expect(page.getByRole('progressbar', { name: '6 kg de chemin fait sur 18' })).toHaveAttribute('aria-valuenow', '33');

  await page.getByRole('button', { name: 'Modifier', exact: true }).click();
  const d = page.getByRole('dialog', { name: 'Modifier l\'objectif' });
  await expect(d.getByLabel('Unité')).toBeDisabled();
  await d.getByLabel('Cible').fill('80');
  await d.getByLabel('Raison du changement (facultatif)').fill('plus réaliste');
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(d).toBeHidden();
  await expect(page.getByText('6 kg de chemin fait sur 16')).toBeVisible();
  await expect(page.getByRole('region', { name: 'Historique des changements' })).toContainText('Cible : 78 → 80 (plus réaliste)');

  await page.getByRole('button', { name: 'Libérer' }).click();
  await page.getByRole('dialog', { name: 'Libérer cet objectif' }).getByRole('button', { name: 'Confirmer' }).click();
  await expect(page.getByText(/Objectif · Libéré/)).toBeVisible();
  await page.goto('./#/objectifs');
  await expect(page.getByRole('list', { name: 'Objectifs libéré' })).toContainText('Poids de forme');
});

test('événement : fin avant début → « le lendemain », vues semaine et mois, À venir, corbeille', async ({ page }) => {
  await page.goto('./');
  const tomorrow = await dayOffset(page, 1);
  await page.getByRole('button', { name: 'Ajouter' }).filter({ visible: true }).first().click();
  await page.getByRole('dialog', { name: 'Ajouter' }).getByRole('button', { name: 'Un événement' }).click();
  const d = page.getByRole('dialog', { name: 'Nouvel événement' });
  await d.getByLabel('Événement', { exact: true }).fill('Garde de nuit');
  await d.getByLabel('Date', { exact: true }).fill(tomorrow);
  await d.getByLabel('Début').fill('22:00');
  await d.getByLabel('Fin (facultatif)').fill('06:00');
  await expect(d.getByRole('button', { name: 'Enregistrer' })).toBeDisabled();
  await d.getByRole('button', { name: 'Oui, le lendemain' }).click();
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(d).toBeHidden();

  await expect(page.getByRole('list', { name: 'Prochains événements' })).toContainText('Garde de nuit');
  await page.goto(`./#/calendrier?vue=semaine&date=${tomorrow}`);
  await expect(page.getByRole('list', { name: 'Événements' }).first()).toContainText('22:00–06:00');
  await page.getByRole('button', { name: 'mois' }).click();
  await expect(page.getByRole('gridcell', { name: /1 élément/ }).first()).toBeVisible();
  // Événement sur deux jours : visible aussi le lendemain, en vue jour.
  await page.goto(`./#/calendrier?vue=jour&date=${await dayOffset(page, 2)}`);
  await page.getByRole('button', { name: /Garde de nuit/ }).click();
  const e = page.getByRole('dialog', { name: 'Modifier l\'événement' });
  await e.getByRole('button', { name: 'Supprimer' }).click();
  await page.getByRole('alertdialog').or(page.getByRole('dialog', { name: /corbeille/ })).getByRole('button', { name: 'Mettre à la corbeille' }).click();
  await expect(page.getByText('Rien de prévu ce jour-là.')).toBeVisible();
  await page.goto('./#/corbeille');
  await expect(page.getByText('Garde de nuit')).toBeVisible();
});

test('événement à une heure inexistante (passage à l\'heure d\'été) : averti, gardé tel quel', async ({ page }) => {
  await page.goto('./#/calendrier?vue=jour&date=2027-03-28');
  await page.getByRole('button', { name: 'Événement' }).click();
  const d = page.getByRole('dialog', { name: 'Nouvel événement' });
  await d.getByLabel('Événement', { exact: true }).fill('Train de nuit');
  await d.getByLabel('Début').fill('02:30');
  await expect(d.getByText(/02:30 n'existe pas ce jour-là/)).toBeVisible();
  await d.getByLabel('Fuseau horaire').fill('Mars/Olympus');
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(d.getByText('Fuseau horaire inconnu.')).toBeVisible();
  await d.getByLabel('Fuseau horaire').fill('Europe/Paris');
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(d).toBeHidden();
  await expect(page.getByRole('list', { name: 'Événements' })).toContainText('02:30');
});

test('tâche avec créneau : affichée dans le calendrier du jour', async ({ page }) => {
  await page.goto('./');
  const today = await dayOffset(page, 0);
  await page.goto(`./#/calendrier?vue=jour&date=${today}`);
  await page.getByRole('button', { name: 'Tâche', exact: true }).click();
  const d = page.getByRole('dialog', { name: 'Nouvelle tâche' });
  await d.getByLabel('Tâche', { exact: true }).fill('Fiche de révision UE 1');
  await d.getByLabel('Réserver un créneau').check();
  await d.getByLabel('Début').fill('23:30');
  await d.getByLabel('Durée (min)').fill('60');
  await d.getByRole('button', { name: 'Enregistrer' }).click();
  await expect(page.getByRole('list', { name: 'Tâches prévues' })).toContainText('23:30–00:30 (+1 j)');
});
