# Changelog — LIFE OS

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Numérotation : 0.x pendant le MVP.

## [0.2.0] — 2027-01-01 — Étape 2 « Habitudes + Aujourd'hui »

### Ajouté
- **Habitudes** :
  - créer, modifier, réordonner, archiver ou réactiver, mettre à la corbeille ;
  - fréquence quotidienne, jours précis, X par semaine ou X par mois ;
  - objectif oui/non ou en quantité ;
  - un changement de fréquence crée une version datée, et les jours passés gardent l'ancienne règle.
- **Détail d'une habitude** :
  - régularité sur 30 jours, total, série et meilleure série ;
  - plante à 5 stades, qui ne régresse jamais ;
  - grille modifiable des 12 dernières semaines (fait, repos, vide) ;
  - historique des fréquences ; journée au repos.
- **Aujourd'hui** :
  - progression en mots (« 2 habitudes sur 3 ») avec anneau, ruban de la semaine ;
  - habitudes cochables ou avec compteur ;
  - tâches du jour avec ajout rapide ;
  - « Reste d'hier et d'avant » : jamais déplacé en silence.
- **Tâches** :
  - priorité, date prévue, échéance, créneau horaire, sous-tâches, domaine ;
  - report en un geste (aujourd'hui, demain, +1 semaine), abandon avec trace ;
  - corbeille avec confirmation ;
  - page « Tâches » regroupée.
- **Bouton « + » global** (raccourci « n » sur ordinateur).
- Tests :
  - 106 tests unitaires : état du jour, plante, tâches du jour, fréquences, saisies sur IndexedDB ;
  - 34 tests de bout en bout, dont le passage de minuit avec une horloge simulée.

## [0.1.0] — 2027-01-01 — Étape 1 « Fondations »

### Ajouté
- Projet Vite 8, React 19, TypeScript 5.9 strict et Tailwind 4, avec les jetons de design jour et soir. Polices Fraunces et Figtree auto-hébergées.
- Navigation responsive : barre latérale sur ordinateur, barre du bas et page « Plus » sur mobile. Les modules à venir sont signalés et non cliquables.
- Écran **Aujourd'hui** : date logique et rappel de sauvegarde.
- **Réglages** : prénom, thème, début de semaine, heure de début de journée, fréquence du rappel.
- **Domaines de vie** : création, renommage, mise à la corbeille. Nom unique parmi les domaines actifs.
- **Base locale** Dexie et dépôt générique : validation stricte, références, unicité, horodatage, comptage des modifications.
- **Corbeille** : suppression groupée par opération, restauration, suppression définitive avec mot de confirmation, vidage.
- **Sauvegardes** :
  - export canonique avec empreinte SHA-256, relu avant d'être proposé ;
  - confirmation explicite que le fichier a été enregistré ;
  - import vérifié en 12 étapes, avec aperçu et retour à l'état d'avant ;
  - 3 instantanés internes ;
  - sauvegarde automatique dans un dossier (Chrome et Edge ordinateur), avec relecture, vérification et rotation sur 14 copies.
- **Stockage durable** (état et demande) et **Vérifier mes données** (contrôle d'intégrité).
- **PWA** installable et hors ligne, mise à jour sur demande. Content-Security-Policy stricte au build.
- Domaine pur, prêt pour les étapes suivantes : dates logiques, fuseaux, sommeil, fréquences d'habitudes, progression des objectifs, migrations.
- Tests :
  - 83 tests unitaires, qui passent sous 4 fuseaux ;
  - 22 tests de bout en bout : ordinateur et mobile, hors ligne, aucune requête externe, Chromium réel pour l'API de fichiers ;
  - 82 contrôles de règles.
