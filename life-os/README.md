# LIFE OS

Système personnel pour organiser sa vie : journée, habitudes, calendrier, objectifs, santé, journal et bilan hebdomadaire.
**Local-first** : tes données restent dans ton navigateur, sans compte ni serveur. **0 €**, **hors ligne** (PWA), en français.

> **État : étape 1 « Fondations » terminée** (version 0.1.0). Socle fiable et installable, sans module métier pour l'instant.
> Les habitudes arrivent à l'étape 2. Voir [`docs/ROADMAP.md`](docs/ROADMAP.md).

## Ce qui fonctionne aujourd'hui

- Écran **Aujourd'hui** : salutation, date logique (réglable si tu te couches après minuit) et rappel de sauvegarde.
- **Réglages** : prénom, thème jour/soir/automatique, début de semaine, heure de début de journée, rappel de sauvegarde.
- **Domaines de vie** : créer, renommer, mettre à la corbeille.
- **Sauvegarde** :
  - export d'un fichier vérifié par empreinte SHA-256, puis confirmation explicite que tu l'as bien enregistré ;
  - import contrôlé : aperçu, remplacement en une seule transaction, possibilité de revenir à l'état d'avant ;
  - sauvegarde automatique dans un dossier, seulement sur Chrome ou Edge ordinateur.
- **Corbeille** : restauration groupée, suppression définitive après avoir tapé un mot de confirmation.
- **Stockage** : état « durable » du navigateur et espace utilisé. **Vérifier mes données** : contrôle d'intégrité complet.
- **PWA** : installable et utilisable sans réseau. Polices auto-hébergées, aucune requête vers l'extérieur (vérifié par test).

Les modules pas encore construits apparaissent dans la navigation marqués « à venir » et ne sont pas cliquables.

## Démarrer

Prérequis : Node 22 ou plus récent.

```bash
cd life-os
npm ci
npm run dev        # développement : http://localhost:5173
npm run build      # build de production dans dist/ (vérifie aussi les types)
npm run preview    # sert dist/ : http://localhost:4173
```

## Tests

```bash
npm test             # 83 tests unitaires (domaine, IndexedDB via fake-indexeddb, sauvegardes, corruption)
npm run e2e          # 22 tests de bout en bout Playwright (build de production, ordinateur + mobile, Chromium réel)
npm run typecheck    # TypeScript strict
npm run check:rules  # 82 contrôles des règles de conception, sous 4 fuseaux horaires
```

Tests manuels (iPhone, vrai dossier de sauvegarde) : [`docs/TESTS-IPHONE.md`](docs/TESTS-IPHONE.md).

## Documentation

| Fichier | Contenu |
|---|---|
| [`docs/CONCEPTION.md`](docs/CONCEPTION.md) | Conception validée (v3) : modèle, règles, design, plan |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Organisation du code, choix techniques, sécurité |
| [`docs/DATA.md`](docs/DATA.md) | Base locale, tables, format d'export, règles d'intégrité |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | Étapes et état d'avancement |
| [`CHANGELOG.md`](CHANGELOG.md) | Historique des versions |
| [`coordination/`](coordination/) | Canal de travail avec ChatGPT |

## Données et vie privée

Tout est stocké dans IndexedDB, dans **ce** navigateur et sur **cet** appareil. Rien n'est envoyé nulle part.
La contrepartie : si tu vides les données du navigateur ou changes d'appareil sans fichier de sauvegarde, tes données sont perdues.
L'app te le rappelle tant que des modifications ne sont pas sauvegardées.
