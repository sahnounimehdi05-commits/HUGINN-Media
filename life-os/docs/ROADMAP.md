# Feuille de route — LIFE OS

Détail de chaque étape : [`CONCEPTION.md`](CONCEPTION.md) §11.1. Chaque étape se termine par une démonstration et une validation de l'utilisateur avant de passer à la suivante.

| Étape | Contenu | État |
|---|---|---|
| 0. Conception | CONCEPTION v3 + 82 contrôles de règles | ✅ Validée le 01/01/2027 |
| 1. Fondations | Projet, design system, navigation, Dexie, schémas, intégrité, migrations, sauvegardes complètes, corbeille, réglages, PWA | ✅ Livrée (v0.1.0), **en attente de ta validation** |
| 2. Habitudes + Aujourd'hui | Habitudes et fréquences, accueil du jour, tâches, ajout rapide, passage de minuit | ⏳ Prochaine |
| 3. Calendrier + Objectifs | Vues, événements, blocs horaires ; objectifs, étapes et examens (DCG), « Échéances » | — |
| 4. Santé + Journal | Poids, sommeil, activité ; journal et recherche | — |
| 5. Bilan hebdo + IA copier-coller | Bilan en 8 étapes, « Préparer pour Claude » | — |
| 6. Validation v1.0 | Accessibilité, performances, checklist iPhone complète | — |
| 7+. Après MVP | Projets, Insights, récurrence, import .ics, synchronisation… | Selon l'usage |

## Reste ouvert après l'étape 1

- **CI GitHub Actions** : reportée, car elle toucherait `.github/` du dépôt HUGINN (voir ARCHITECTURE.md).
- **Tests manuels sur iPhone et dans un vrai dossier** sous Chrome : à faire par toi ([`TESTS-IPHONE.md`](TESTS-IPHONE.md)).
- **Mode démo** avec des données d'exemple dans une base séparée : prévu quand il y aura des modules à montrer (étape 2 ou 3).
