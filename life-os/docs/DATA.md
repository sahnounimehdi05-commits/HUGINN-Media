# Données — LIFE OS

Les règles complètes sont dans [`CONCEPTION.md`](CONCEPTION.md) §4 et §5. Ce document décrit ce qui est implémenté (version de schéma **1**).

## Stockage

- **IndexedDB**, base `lifeos`, dans le navigateur de l'appareil. Aucune copie ailleurs, sauf tes fichiers de sauvegarde.
- Versions d'**index** Dexie (`data/db.ts`) : on ajoute un `db.version(n)`, on ne modifie jamais une version publiée.
- Versions de **données** (`domain/migrations.ts`) : `CURRENT_SCHEMA_VERSION = 1`. Chaque migration `n → n+1` est une fonction pure. Un fichier d'une version future est refusé.

## Tables

Toutes les entités ont les champs communs `id` (UUID), `createdAt`, `updatedAt` (instants UTC ISO), `deletedAt` et `deletionId` (corbeille).

| Table | Rôle | Clé unique | Utilisée dès |
|---|---|---|---|
| `areas` | Domaines de vie | `name`, parmi les éléments **actifs**, sans tenir compte de la casse | étape 1 |
| `habits`, `habitLogs` | Habitudes et réalisations | `[habitId+date]`, **toutes lignes** (index unique réel) | étape 2 |
| `tasks` | Tâches (bloc horaire ⇒ date planifiée) | — | étape 2 |
| `events` | Événements (heure murale + fuseau) | — | étape 3 |
| `goals`, `milestones`, `goalCheckins`, `goalRevisions` | Objectifs, étapes (dont examens avec `attempts[]`), mesures, révisions | — | étape 3 |
| `measurements`, `sleepLogs`, `activitySessions`, `healthNotes` | Santé minimale | `[kind+date]` ; `date` pour le sommeil | étape 4 |
| `journalEntries`, `journalPrompts` | Journal | — | étape 4 |
| `weeklyReviews` | Bilans | `weekStart` | étape 5 |
| `settings`, `meta` | Réglages (dont l'état de sauvegarde) ; version, identifiant d'appareil | — | étape 1 |
| `snapshots` | Instantanés internes avant import (3 au plus) : **ce ne sont pas des sauvegardes** | — | étape 1 |
| `handles` | Dossier choisi pour la sauvegarde automatique | — | étape 1 |

Les schémas de toutes les tables existent et sont testés dès maintenant. Seuls les domaines de vie sont créables depuis l'interface à l'étape 1.

## Références

Elles sont déclarées dans `domain/registry.ts`.

- **Composition** : l'enfant n'existe pas sans son parent (étape → objectif, réalisation → habitude). Il part à la corbeille avec lui, sous le même `deletionId`, et revient avec lui.
- **Association** : un lien facultatif (tâche → objectif). Il est conservé tant que la cible est dans la corbeille, ce qui permet de la restaurer, et remis à `null` à la suppression définitive.
- Une écriture vers une cible absente ou dans la corbeille est refusée (`BrokenReference`).

## Clés uniques et corbeille

- **Cocher puis décocher** une habitude réutilise la même ligne ; décocher n'est pas une suppression visible.
- **Saisie unique** (poids, nuit, bilan) avec `upsertUnique` :
  - si la valeur existe déjà, l'app demande : remplacer ou annuler ;
  - si elle est dans la corbeille : restaurer ou remplacer ;
  - seule une suppression définitive libère la clé.

## Fichier d'export

```json
{
  "format": "life-os-export",
  "schemaVersion": 1,
  "appVersion": "0.1.0",
  "exportedAt": "2027-01-01T08:00:00.000Z",
  "deviceId": "…uuid…",
  "counts": { "areas": 2, "…": 0 },
  "checksum": { "algo": "SHA-256", "value": "…64 caractères hexadécimaux…" },
  "data": { "areas": [ … ], "…": [ … ], "settings": [ … ], "meta": [ … ] }
}
```

- Le fichier contient **toutes** les tables, corbeille comprise, plus les réglages et les métadonnées. Les instantanés et le dossier choisi n'y sont pas.
- L'**empreinte** est calculée sur une forme canonique de `data` (`data/backup/canonical.ts`) : tables dans un ordre fixe, lignes triées par `id`, clés triées. Les mêmes données donnent donc toujours la même empreinte.
- Nom du fichier : `life-os-AAAA-MM-JJ-HHMM.json` ; `life-os-auto-…` pour la sauvegarde automatique.

## Import

Dans l'ordre (`data/backup/importFile.ts`) :

1. taille ≤ 50 Mo ;
2. JSON valide ;
3. format et version ;
4. empreinte (on peut passer outre explicitement si elle ne correspond pas) ;
5. migration ;
6. schéma strict de **chaque** enregistrement ;
7. contrôle d'intégrité ;
8. aperçu ;
9. confirmation en tapant « remplacer » ;
10. instantané de l'état actuel ;
11. remplacement dans **une seule transaction** ;
12. vérification après coup.

Ce qui est conservé de l'appareil qui importe : son état de sauvegarde et son identifiant d'appareil. Le fichier décrit les données, pas l'historique des sauvegardes de cet appareil.

En cas d'échec, la base est inchangée. C'est testé par une panne simulée au milieu de l'écriture.

## État de sauvegarde

Il est stocké dans `settings.backup` (`domain/backupState.ts`).

- `lastExportGeneratedAt` : un fichier a été produit **et relu**. Ce n'est pas une preuve de sauvegarde.
- `lastBackupConfirmedAt` : tu as confirmé avoir enregistré le fichier, **ou** une copie automatique a été écrite, relue et vérifiée.
- `changesSinceConfirmed` : alimente le rappel, affiché s'il y a des modifications et que la dernière confirmation date de plus de N jours.
