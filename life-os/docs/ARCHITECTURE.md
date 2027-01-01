# Architecture — LIFE OS

Version 0.1.0 (étape 1). La conception de référence est [`CONCEPTION.md`](CONCEPTION.md) ; ce document décrit le code tel qu'il existe.

## Vue d'ensemble

```
src/
  domain/        Règles pures, sans navigateur ni base : testables partout, sous n'importe quel fuseau
    dates.ts, timezones.ts    LocalDate, date logique, heures murales ambiguës ou inexistantes
    habits.ts, goals.ts, sleep.ts   Règles des étapes 2 à 4, déjà écrites et testées
    backupState.ts            État de sauvegarde : fichier généré ≠ sauvegarde confirmée
    schemas/                  Schémas Zod stricts de toutes les entités + réglages
    registry.ts               Registre des tables : schéma, références, unicité, index, corbeille
    integrity.ts              Contrôle d'intégrité d'un jeu de données complet
    migrations.ts             Migrations de données entre versions de schéma
  data/          Tout ce qui touche IndexedDB
    db.ts                     Base Dexie ; index déduits du registre
    repo.ts                   SEUL point d'écriture : validation, références, unicité, corbeille
    settings.ts               Réglages et métadonnées
    backup/                   Export canonique, import vérifié, instantanés, sauvegarde dans un dossier
  app/           Assemblage : fournisseurs React, routeur, thème, PWA, date du jour, déclencheurs
  ui/            Composants de base (Button, Sheet, ConfirmDialog, Field, Section…)
  features/      Écrans : today, settings, trash, backup, placeholder
```

**Règle de dépendance** : `domain` n'importe rien d'autre ; `data` n'importe que `domain` ; `features` passe par `app`, `data` et `ui`.

## Choix techniques

| Sujet | Choix | Raison |
|---|---|---|
| Build | Vite 8 | Application 100 % statique, aucun serveur (§12.1) |
| UI | React 19, React Router 8 (routeur à hash) | Le hash marche sur tout hébergement statique et hors ligne, sans réécriture d'URL |
| Langage | **TypeScript 5.9.3** strict (`noUncheckedIndexedAccess`) | La 7.x est trop récente pour un socle qui doit durer |
| Styles | Tailwind 4, jetons en variables CSS (`--lo-*`), thème sombre par `[data-theme=soir]` | Un seul jeu de jetons, contrastes vérifiés (`check:rules`) |
| Données | Dexie 4 sur IndexedDB, `dexie-react-hooks` | Transactions, index composés, requêtes réactives |
| Validation | Zod 4 (`z.strictObject`) | Tout champ inconnu est refusé, à l'écriture comme à l'import |
| Dialogues | Radix Dialog | Focus, Échap et lecteurs d'écran gérés correctement |
| Polices | Fraunces (axe SOFT) et Figtree via `@fontsource-variable`, sous-ensembles latin et latin-ext | Auto-hébergées, environ 147 Ko, précachées |
| PWA | vite-plugin-pwa 2 (generateSW, mise à jour **sur demande**) | Jamais de rechargement surprise pendant une saisie |
| Tests | Vitest 5 + fake-indexeddb ; Playwright 1.63 (aligné sur le Chromium installé) | — |

Les polices : `scripts/gen-fonts-css.mjs` génère `src/styles/fonts.css` à partir des fichiers Fontsource, en ne gardant que les blocs latin et latin-ext. L'axe SOFT de Fraunces est disponible dans le paquet (`soft.css`) : les fichiers `.woff2` n'ont pas eu besoin d'être sous-ensemblés à la main.

Les icônes PNG sont générées à partir de `public/icons/icon.svg` par `scripts/gen-icons.mjs`.

## Principes appliqués dans le code

- **Une seule porte d'écriture.** `Repo` (`data/repo.ts`) valide avec Zod et vérifie les références et l'unicité dans **une** transaction. Il horodate (`createdAt` immuable, `updatedAt` à chaque écriture) et compte les modifications pour le rappel de sauvegarde.
- **Rien n'est effacé sans confirmation.** Voir `softDelete`, `restore` et `purge` :
  - la suppression est douce, avec un `deletionId` partagé par le parent et ses enfants (composition) ;
  - la restauration se fait par opération ;
  - la purge n'est possible que depuis la corbeille : elle efface aussi les enfants et remet à `null` les liens d'association.
- **Date du jour calculée en un seul endroit** (`app/today.tsx`). Elle est recalculée au retour au premier plan, à la frontière de jour et toutes les 60 s. Un changement de jour ne modifie aucune donnée.
- **Sauvegarde automatique opportuniste** (`app/autoBackupTriggers.ts`) : au lancement, au retour au premier plan et toutes les 50 modifications, uniquement quand l'app est ouverte. Jamais à la fermeture.
- **Horloge injectable** (`data/clock.ts`) pour des tests déterministes.

## Sécurité et vie privée

- **Content-Security-Policy** injectée au build (`vite.config.ts`, placeholder `<!--CSP-->` dans `index.html`) : `default-src 'self'`, `connect-src 'self'`, `form-action 'none'`, `object-src 'none'`. Elle n'est pas appliquée en dev, pour que le rechargement à chaud de Vite fonctionne.
- **Aucune requête externe** : vérifié par le test e2e « accueil », qui échoue si une requête quitte l'origine de l'app.
- **Import** : 50 Mo au plus. Le JSON est analysé sans `eval`, puis chaque enregistrement passe par un schéma strict et un contrôle d'intégrité **avant** toute écriture.
- **`npm audit`** : 4 vulnérabilités « modérées » dans `minimatch`/`glob`. Elles viennent de `workbox-build`, utilisé **uniquement au build** par vite-plugin-pwa, et n'apparaissent pas dans le code livré. `npm audit --omit=dev` donne 0 vulnérabilité. À revoir à la prochaine version de vite-plugin-pwa ; `npm audit fix --force` rétrograderait le plugin et n'est pas appliqué.

## Taille

Le JS de production fait environ 632 Ko minifié, **196 Ko compressé en gzip**, dont React DOM, React Router, Zod et Dexie. Il est précaché une fois par le Service Worker et chargé ensuite depuis le cache.

Piste si cela devient gênant : passer à `zod/mini` et découper le code par écran, à partir de l'étape 3.

## Non fait à l'étape 1 (assumé)

- **Intégration continue (CI)** : un workflow GitHub Actions toucherait le dossier `.github/` du dépôt HUGINN, commun aux deux projets. Elle est reportée jusqu'à la création d'un dépôt dédié (décision §12.6) ou un accord explicite.
- **WebKit** (moteur de Safari) : indisponible dans l'environnement de test. Les tests sur iPhone réel sont faits à la main ([`TESTS-IPHONE.md`](TESTS-IPHONE.md)).
