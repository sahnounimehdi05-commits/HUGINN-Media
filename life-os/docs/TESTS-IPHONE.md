# Tests manuels — LIFE OS

Ces vérifications ne peuvent pas être automatisées dans l'environnement de développement : pas de moteur WebKit, pas de vrai sélecteur de dossier.
Compte environ 15 minutes par étape. Note le résultat (✅ / ❌ + détail) et transmets-le, par exemple dans `coordination/INBOX.md`.

**Avant de commencer** : l'app doit être servie en **HTTPS** (ou sur `localhost`) pour que le Service Worker fonctionne.
LIFE OS n'est **pas encore déployée** ; le déploiement demande ton accord.
En attendant, tu peux la tester sur ordinateur avec `npm run build && npm run preview`.

## A. iPhone (Safari) — à refaire à chaque étape

| # | Vérification | Étape 1 |
|---|---|---|
| 1 | Partager → « Sur l'écran d'accueil », puis lancer depuis l'icône : plein écran, icône et nom « LIFE OS » corrects | |
| 2 | Mode avion, fermer l'app puis la rouvrir : elle s'ouvre et les données sont là | |
| 3 | Créer un domaine de vie, fermer complètement l'app (balayer), la rouvrir : le domaine est là | |
| 4 | Réglages → Exporter : le menu de partage propose « Enregistrer dans Fichiers ». Enregistrer, puis confirmer « Oui, il est enregistré » | |
| 5 | Réimporter ce fichier depuis Fichiers : l'aperçu est correct, « remplacer », puis « Revenir à l'état d'avant » fonctionne | |
| 6 | Clavier ouvert dans un champ d'une feuille (ex. « Pour confirmer, écris… ») : le champ reste visible | |
| 7 | Encoche et barre d'accueil : rien n'est masqué, en haut comme dans la barre du bas | |
| 8 | Thème sombre du système, « Réduire les animations », grande taille de texte : lisible, rien ne déborde | |
| 9 | Réglages → Stockage : noter l'état « Stockage durable » avant et après installation sur l'écran d'accueil | |
| 10 | *Test long* : ne pas ouvrir l'app pendant 8 jours, puis vérifier que les données sont toujours là | |

## B. Sauvegarde automatique dans un dossier — Chrome ou Edge sur ordinateur

Les tests automatiques couvrent l'écriture par flux, la relecture, l'empreinte et la rotation dans le vrai Chromium, via le système de fichiers privé du navigateur.
Ils ne peuvent pas ouvrir le sélecteur de dossier ni simuler l'autorisation :

| # | Vérification | Étape 1 |
|---|---|---|
| B1 | Réglages → « Choisir un dossier » : choisir un dossier vide. Un fichier `life-os-auto-….json` apparaît, et « Dernière copie réussie » est renseignée | |
| B2 | Fermer le navigateur, le rouvrir sur LIFE OS : le bandeau demande l'autorisation ; « Autoriser et sauvegarder » l'accorde et écrit une copie | |
| B3 | Importer une copie automatique : elle est acceptée | |
| B4 | « Arrêter » : plus aucune copie n'est écrite | |

## C. Installation sur ordinateur (Chrome ou Edge)

| # | Vérification | Étape 1 |
|---|---|---|
| C1 | Icône d'installation dans la barre d'adresse → installer : l'app s'ouvre dans sa propre fenêtre | |
| C2 | Après une nouvelle version : le bandeau « Une nouvelle version est prête » apparaît, et « Mettre à jour » recharge l'app sans perte | |
