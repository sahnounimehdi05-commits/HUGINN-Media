# LIFE OS — Dossier de conception

> **Version 2**, 21 décembre 2026. Révision après la revue de ChatGPT (`coordination/INBOX.md`).
> **Statut : proposition à valider.** Aucune ligne de code applicatif n'a été écrite.
> Les points revus sont marqués **[v2]**. Le journal des changements se trouve à la fin (§12).

---

## 0. Résumé

| Question | Réponse courte |
|---|---|
| Faisable à 0 € ? | **Oui.** Tout tourne dans le navigateur, avec un hébergement statique gratuit et aucune API payante. |
| Stack | **Vite + React + TypeScript + Tailwind v4 + composants Radix/shadcn retravaillés + Dexie (IndexedDB) + Zod + date-fns + PWA.** Next.js et Recharts sont écartés du MVP (§2). |
| Plus gros risque | **La perte de données.** **[v2]** Le stockage du navigateur n'est jamais une sauvegarde. Seule une copie *hors du navigateur* (fichier exporté) protège. L'installation PWA et le stockage persistant réduisent le risque d'effacement, sans le supprimer (§5). |
| Plus grosse limite | Pas de synchronisation entre appareils dans le MVP. Le modèle de données y est préparé (§4). |
| Arbitrages de périmètre | Dashboard et Today fusionnés en « Aujourd'hui ». **[v2] Santé minimale ajoutée au MVP.** Projects et Insights après le MVP. Pas de notifications. Jardin d'habitudes en version simple. |
| IA | « Préparer pour Claude » : un texte à copier-coller, sans API ni coût. Une API optionnelle avec la clé de l'utilisateur viendra plus tard. **Aucune communication en temps réel** (§8). |

---

## 1. Diagnostic de faisabilité

### Environnement vérifié (21/12/2026)

- Node.js 22, npm 10, pnpm 10 et Chromium + Playwright sont disponibles. Le registre npm est accessible.
- **WebKit (moteur de Safari) n'est pas installé** dans l'environnement de développement. Les tests automatisés simulent l'iPhone dans Chromium. Ils ne remplacent pas un essai sur un vrai iPhone (§9.4).
- Le dépôt actuel (`HUGINN-Media`) héberge le site HUGINN. LIFE OS vit provisoirement dans `life-os/`, sur une branche qui n'est pas déployée. Un dépôt dédié reste recommandé, mais **la décision est reportée** : pas de nouveau dépôt pour l'instant (consigne de l'INBOX).

### Faisabilité par contrainte

| Contrainte | Faisable ? | Comment |
|---|---|---|
| 0 € | ✅ | Bibliothèques open source et hébergement statique gratuit (ou usage local). |
| Local-first / hors ligne | ✅ | IndexedDB + Service Worker. |
| Données à l'utilisateur | ✅ | Rien ne quitte l'appareil sans action explicite. Export JSON lisible. |
| Responsive | ✅ | Conçu d'abord pour le mobile. |
| Durabilité sur des années | ✅ sous conditions | Schéma versionné, migrations testées, logique métier isolée (§4.7). |
| IA facultative | ✅ | Copier-coller dans le MVP (§8). |
| Synchronisation multi-appareils | ⚠️ Hors MVP | Impossible sans intermédiaire. |
| Notifications / rappels | ⚠️ Hors MVP | Pas fiables sans serveur, surtout sur iOS. |

---

## 2. Stack technique

| Choix | Rôle | Pourquoi |
|---|---|---|
| **React 19 + TypeScript** | Interface ; vérification de cohérence du code. | Standard, durable, et limite les bugs de données. |
| **Vite + React Router** (au lieu de Next.js) | Outil de construction et navigation. | Next.js vise les sites avec serveur. LIFE OS n'a **aucun serveur** : le rendu serveur compliquerait tout (IndexedDB inaccessible côté serveur, erreurs d'hydratation) sans aucun gain. Vite produit des fichiers statiques simples. |
| **Tailwind CSS v4** | Styles à partir des jetons de design (§9). | Rapide, cohérent, ne livre que les styles utilisés. |
| **shadcn/ui (base Radix), retravaillé** | Fenêtres, menus, sélecteurs. | Le code est copié dans le projet. On garde l'accessibilité (clavier, lecteurs d'écran) et **on refait entièrement l'apparence**. |
| **Dexie.js** (IndexedDB) | Base locale. | Mature, avec migrations, transactions et requêtes réactives. |
| **Zod** | Validation des formulaires, de l'import et des migrations. | Un seul schéma pour les trois usages. |
| **date-fns** (+ `fr`) | Calendrier. | Arithmétique sur les dates calendaires, fiable aux changements d'heure (§6). |
| **lucide-react** | Icônes. | Fines et cohérentes ; seules les icônes utilisées sont livrées. |
| **@fontsource** | Polices **auto-hébergées** (§9.3). | Hors ligne, aucun appel à Google. |
| **vite-plugin-pwa** | Installation et hors ligne. | Met l'application en cache. |
| **Vitest + fake-indexeddb**, **Playwright** | Tests unitaires et de bout en bout. | Playwright simule l'horloge, le fuseau, le mode hors ligne et les écrans mobiles. |

**Écartés :**
- Recharts dans le MVP : lourd, et un look « finance ». Les petits graphiques seront en SVG sur mesure. À réévaluer pour Insights.
- Redux/Zustand : la base est déjà la source de vérité.
- Éditeur de texte riche.
- Bibliothèque de formulaires.
- Backend et comptes utilisateurs.

---

## 3. Architecture

```
┌──────────────────────────── Navigateur ────────────────────────────┐
│ Interface React (pages, composants)                                 │
│    │ lecture réactive (useLiveQuery)        │ écriture via actions  │
│    ▼                                        ▼                       │
│ Dépôts (habitRepo, taskRepo…) : validation Zod, horodatage,         │
│ unicité, références, suppression douce, transactions                │
│    ▼                                                                │
│ Dexie → IndexedDB « lifeos »  ·  base séparée « lifeos-demo »       │
│                                                                     │
│ Domaine pur (sans React ni base) : dates logiques, fréquences,      │
│ séries, progression, bilans, contrôle d'intégrité, migrations       │
│                                                                     │
│ Service Worker : application en cache (pas les données)             │
└─────────────────────────────────────────────────────────────────────┘
   ▲▼ export / import JSON = la seule vraie sauvegarde (§5)
```

### Organisation des dossiers

```
src/
├─ app/        routes, mise en page, navigation, fournisseur « aujourd'hui »
├─ ui/         design system (Button, Sheet, Dialog, Checkbox, Ring…)
├─ domain/     logique pure, testée
│  ├─ schemas/   un schéma Zod par entité
│  ├─ dates/     LocalDate, date logique, semaines, durées
│  ├─ habits/    fréquences, échéances, séries, régularité, plante
│  ├─ goals/     progression (§4.4)
│  ├─ health/    durée de sommeil, agrégats simples
│  ├─ review/    instantanés de bilan
│  └─ integrity/ contrôle d'intégrité, migrations de fichiers
├─ data/       Dexie : db.ts, versions, dépôts, backup/ (export, import, snapshots)
├─ features/   today/ habits/ calendar/ goals/ health/ journal/ review/ settings/ trash/
├─ ai/         générateurs de contexte + interface fournisseur
└─ lib/
```

Règles :
- Un composant fait au plus ~200 lignes.
- **Toute écriture passe par un dépôt** : aucun composant n'écrit directement en base.
- Le domaine n'importe ni React ni Dexie.

### Navigation

- **Ordinateur :** barre latérale avec Aujourd'hui · Calendrier · Habitudes · Objectifs · Santé · Journal · Bilan, puis Réglages.
- **Mobile :** barre du bas avec Aujourd'hui · Calendrier · Habitudes · Journal · Plus. « Plus » donne accès à Objectifs, Santé, Bilan, Réglages et Corbeille.
- **Bouton « + » global** pour ajouter une tâche, un événement, une note de journal ou une mesure de santé.
- Raccourcis clavier sur ordinateur.

---

## 4. Modèle de données **[v2 — refondu]**

### 4.1 Champs transversaux

**Toutes** les entités enregistrées portent les mêmes champs, y compris les « petites » : `HabitLog`, `Milestone`, `GoalCheckin`, `GoalRevision`, `Measurement`, `ActivitySession`, `HealthNote`.

| Champ | Type | Règle |
|---|---|---|
| `id` | UUID v4 (`crypto.randomUUID`) | Généré sur l'appareil. Immuable, jamais réutilisé. |
| `createdAt` | ISO 8601 UTC | Immuable. |
| `updatedAt` | ISO 8601 UTC | Mis à jour par le dépôt à **chaque** écriture, suppression et restauration comprises. |
| `deletedAt` | ISO 8601 UTC ou `null` | Suppression douce. |
| `deletionId` | UUID ou `null` | Identifie **une opération de suppression**. Tous les enregistrements supprimés ensemble (parent + enfants) partagent la même valeur, ce qui permet une restauration exacte (§4.6). |

Les deux **singletons** `Settings` et `Meta` ont un `id` fixe (`"settings"`, `"meta"`) et un `updatedAt`. Ils ne sont jamais supprimés.

Types de valeurs :
- `LocalDate` = `"AAAA-MM-JJ"` (validé, date réelle).
- `WallTime` = `"HH:mm"`.
- Les nombres sont finis (`Number.isFinite`).
- Les textes sont nettoyés des espaces en début et en fin, avec des longueurs maximales définies dans les schémas.

### 4.2 Entités

```ts
// ── Transversal ─────────────────────────────────────────
Area            name, colorToken, icon, order, archivedAt?

// ── Habitudes ───────────────────────────────────────────
Habit           title, description?, areaId?, goalId?, icon, colorToken, order,
                target: { kind:'check' } | { kind:'quantity', amount, unit },
                schedule: ScheduleVersion[],    // trié par `from`, au moins 1 élément
                startDate: LocalDate, archivedAt?
ScheduleVersion { from: LocalDate,
                  frequency: {type:'daily'} | {type:'weekdays', days:(1..7)[]}
                           | {type:'perWeek', count:1..7} | {type:'perMonth', count:1..31} }
HabitLog        habitId, date: LocalDate, value: number ≥ 0, status:'done'|'skipped', note?

// ── Tâches & événements ─────────────────────────────────
Task            title, notes?, status:'todo'|'done'|'cancelled', priority:'high'|'normal'|'low',
                plannedDate?: LocalDate, dueDate?: LocalDate,
                timeBlock?: { start: WallTime, durationMin: 5..1440 },   // exige plannedDate
                areaId?, goalId?, projectId?, milestoneId?, completedAt?, order,
                checklist?: { id, text, done }[]
Event           title, notes?, location?, date: LocalDate, allDay: boolean,
                start?: WallTime, end?: WallTime, endDate?: LocalDate, timeZone: string (IANA),
                areaId?, goalId?, projectId?, recurrence: null    // réservé

// ── Objectifs ───────────────────────────────────────────
Goal            title, why?, horizon:'short'|'medium'|'long',
                status:'active'|'paused'|'achieved'|'released', areaId?,
                startDate: LocalDate, targetDate?: LocalDate,
                progressMode:'milestones'|'metric'|'manual',
                metric?: { unit, baseline, target, source:'checkins'|'weight', decimals:0..2 },
                closedAt?, closingNote?
Milestone       goalId, title, dueDate?, doneAt?, order
GoalCheckin     goalId, date: LocalDate, value: number, note?   // mesures (mode metric) ou % (mode manual)
GoalRevision    goalId, date: LocalDate, field:'baseline'|'target'|'unit'|'progressMode',
                from, to, reason?                                 // trace des changements (§4.4)

// ── Santé (MVP minimal) ─────────────────────────────────
Measurement     kind:'weight', date: LocalDate, value (kg, 20..400), note?
SleepLog        date: LocalDate (= date du réveil), bedtime: LocalDateTime, wakeTime: LocalDateTime,
                timeZone, durationMin (calculée et stockée), quality?: 1..5, note?
ActivitySession date: LocalDate, type: string (liste personnalisable), durationMin: 1..1440,
                effort?: 1..5, distanceKm?, note?
HealthNote      date: LocalDate, text, tags: string[]     // observations, alimentation en texte libre

// ── Journal ─────────────────────────────────────────────
JournalEntry    date: LocalDate, title?, body,
                prompts?: { question, answer }[],   // question copiée : modifier un modèle ne réécrit pas le passé
                mood?: 1..5, tags: string[], goalIds: string[]
JournalPrompt   text, active: boolean, order        // banque de questions modifiable

// ── Bilan hebdomadaire ──────────────────────────────────
WeeklyReview    weekStart: LocalDate (1er jour de la semaine), status:'draft'|'done',
                snapshot?: ReviewSnapshot,           // figé à la clôture
                wins, challenges, lessons, adjustments: string,
                nextPriorities: { text, taskId? }[], completedAt?

// ── Après MVP (schéma réservé, pas d'écran) ─────────────
Project         title, description, status, priority, startDate?, dueDate?, areaId?, goalId?, notes

// ── Système ─────────────────────────────────────────────
Settings        displayName?, weekStartsOn: 1|7, dayStartHour: 0..6, theme, backupReminderDays,
                autoBackup: { enabled, lastRunAt?, lastError? }, lastExportAt?, changesSinceExport
Meta            schemaVersion, deviceId, installedAt
```

`LocalDateTime` = `"AAAA-MM-JJTHH:mm"`, interprété dans le `timeZone` de l'enregistrement.

### 4.3 Clés uniques et index

| Entité | Unicité | Mise en œuvre |
|---|---|---|
| `HabitLog` | `[habitId + date]` | **Index unique Dexie**. Décocher ne supprime pas la ligne : elle reçoit `deletedAt`. Recocher **réutilise la même ligne**. Une ligne existe donc au plus une fois par habitude et par jour, même avec les suppressions douces. |
| `WeeklyReview` | `weekStart` | Index unique, même principe de réutilisation. |
| `Measurement` (poids) | `[kind + date]` | Index unique. Une seconde saisie le même jour **remplace** la valeur, après confirmation. |
| `SleepLog` | `date` | Index unique (une nuit par date de réveil). |
| `Area` | `name` (sans casse, parmi les éléments non supprimés) | Vérifié par le dépôt dans la transaction d'écriture. |
| Autres | aucune | Index non uniques sur `date`, `plannedDate`, `dueDate`, `goalId`, `habitId`, `deletedAt`, `updatedAt`. |

### 4.4 Progression des objectifs **[v2]**

**Mode `metric`.** Le sens se **déduit** des valeurs : il monte si `target > baseline` et descend si `target < baseline`. `baseline = target` est refusé à la validation.

```
current = dernière mesure par date (à date égale : la plus récente en createdAt)
          source 'checkins' → GoalCheckin non supprimés
          source 'weight'   → Measurement(poids) avec date ≥ goal.startDate
raw     = (current − baseline) / (target − baseline)     // même formule dans les deux sens
display = borné entre 0 et 1
```

| Cas | Valeur | Affichage |
|---|---|---|
| Monte : 0 → 10 km, mesure 6,5 | raw 0,65 | 65 % · « 6,5 / 10 km » |
| Descend : 96 → 78 kg, mesure 90 | raw 0,333 | 33 % · « 6 kg de chemin fait sur 18 » |
| Hors plage, du mauvais côté (98 kg) | raw −0,11 | Barre vide, **jamais négative**. Texte : « 2 kg au-dessus du point de départ ». |
| Hors plage, au-delà de la cible (76 kg) | raw 1,11 | Barre pleine. Texte : « Cible dépassée de 2 kg ». |
| Cible atteinte (raw ≥ 1) | — | L'app **propose** de marquer l'objectif comme atteint. Elle ne le clôt **jamais automatiquement**. |
| **Aucune mesure** | `null` | « Pas encore de mesure ». **Jamais 0 %**, car ce serait une information fausse. |
| Une seule mesure, égale au départ | raw 0 | 0 %, ce qui est exact. |

**Changement de cible ou de point de départ :**
- La progression est toujours calculée avec les valeurs **actuelles**.
- Chaque changement crée une `GoalRevision` (« cible passée de 78 à 82 kg le 03/02 »), affichée dans l'historique de l'objectif.
- Les mesures ne sont jamais modifiées.
- Les bilans hebdomadaires déjà clos gardent leur instantané : la progression telle qu'elle était **ce jour-là**.

**Changement d'unité :** interdit s'il existe des mesures dans le MVP (pas de conversion automatique). Il faut créer un nouvel objectif ou supprimer les mesures.

**Précision :** l'objectif fixe le nombre de décimales affichées (`decimals`). Les calculs se font en nombres à virgule, l'arrondi intervient seulement à l'affichage.

**Mode `milestones`.** Progression = étapes faites ÷ étapes non supprimées. Sans aucune étape, la progression vaut `null`.

**Mode `manual`.** La dernière `GoalCheckin` donne un pourcentage entre 0 et 100.

**Hors MVP :** les objectifs de **maintien**, par exemple « rester entre 75 et 78 kg ».

Ces règles sont vérifiées par `docs/verifications/conception-checks.mjs` (§11).

### 4.5 Références

| Type | Exemples | Règle à l'écriture | Si la cible est en corbeille | Si la cible est purgée |
|---|---|---|---|---|
| **Composition** (l'enfant appartient au parent) | HabitLog→Habit · Milestone/GoalCheckin/GoalRevision→Goal | Le parent doit exister et ne pas être supprimé. | L'enfant part en corbeille **avec** le parent, avec le même `deletionId`. | Purge en cascade. |
| **Association** (lien facultatif) | Task/Habit/Event→Goal, →Area · Task→Milestone · JournalEntry.goalIds | La cible doit exister et ne pas être supprimée. | Le lien est **conservé**, mais masqué à l'écran (« sans objectif »). Il réapparaît si la cible est restaurée. | Le lien est mis à `null` (ou retiré du tableau). |

### 4.6 Suppression, restauration, purge

- **Supprimer :** un seul `deletionId` est créé pour toute l'opération. Le parent et tous ses enfants **encore actifs** sont marqués dans la même transaction.
- **Restaurer** (depuis la Corbeille, qui ne liste que les éléments de premier niveau) : tous les enregistrements portant ce `deletionId` sont restaurés. Un enfant supprimé **avant**, séparément, reste supprimé.
- **Restaurer un élément dont une association pointe vers un élément en corbeille :** l'élément est restauré, le lien reste masqué, et un message le signale.
- **Habitude :** l'**archivage** (qui garde tout l'historique visible) est proposé avant la suppression.
- **Purge** (« Vider la corbeille » ou « Supprimer définitivement ») : double confirmation, une seule transaction, cascade des compositions, mise à `null` des associations. **Pas de purge automatique.**
- Décocher une habitude n'est pas une « suppression » visible : cela n'apparaît pas dans la corbeille.

### 4.7 Validation, intégrité et migrations

- **Écriture :** schéma Zod de l'entité, puis références, puis unicité, le tout **dans une transaction** Dexie. Une seule erreur annule l'ensemble.
- **Contrôle d'intégrité** (fonction pure, `domain/integrity`), lancé à chaque import, après chaque migration, et à la demande depuis Réglages → « Vérifier mes données ». Il détecte :
  - les identifiants en double ;
  - les violations d'unicité ;
  - les références orphelines ;
  - les enfants actifs d'un parent supprimé ;
  - les dates invalides ;
  - un `schedule` vide ou non trié ;
  - un `updatedAt` antérieur à `createdAt`.

  Il **signale** les problèmes et propose des réparations explicites. Il ne corrige rien en silence.
- **Migrations :**
  - Deux niveaux : (a) `db.version(n).stores(...)` pour les index ; (b) **fonctions de migration pures** `migrate_n_to_n+1(record)`, partagées entre la base et les **fichiers importés**.
  - Avant toute montée de version de la base, l'app crée un **instantané interne**. Elle propose aussi un export si le dernier date de plus de 7 jours.
  - Chaque migration est testée sur un jeu de données de la version précédente, conservé dans `tests/fixtures/vN.json`. On vérifie ensuite l'idempotence et le contrôle d'intégrité.
  - **Jamais de retour en arrière** : un fichier ou une base d'une version plus récente que l'app est refusé avec un message clair.

---

## 5. Sauvegardes et protection des données **[v2 — refondu]**

### 5.1 Trois choses différentes, à ne jamais confondre

| Mécanisme | Ce qu'il fait | Ce qu'il **ne fait pas** |
|---|---|---|
| **Stockage persistant** (`navigator.storage.persist()`) | Demande au navigateur de ne pas effacer les données **automatiquement** en cas de manque d'espace. Le navigateur peut **refuser**, et l'app affiche le résultat. | Il ne protège pas contre « Effacer les données de navigation », la perte ou la réinitialisation de l'appareil, la désinstallation, ni un bug. |
| **Installation PWA** | Sur Safari/iOS, une app installée sur l'écran d'accueil échappe à la règle d'effacement après 7 jours sans visite. Ailleurs, elle aide le navigateur à accorder le stockage persistant. | **Ce n'est pas une sauvegarde.** Désinstaller l'app supprime ses données. |
| **Sauvegarde** = un fichier **hors du navigateur** | C'est la **seule** protection réelle contre la perte. | — |

L'interface ne dira jamais « vos données sont protégées » parce que l'app est installée. Elle dira : **« Dernière sauvegarde : il y a 3 jours · 42 modifications depuis »**.

### 5.2 Ce qui est prévu

1. **Export manuel**, toujours disponible, sur tous les navigateurs.
   - Il produit un fichier `life-os-AAAA-MM-JJ-HHmm.json`.
   - Sur iOS, il passe par le **menu de partage** (Web Share API avec fichier) quand c'est possible, sinon par un téléchargement. Ces deux chemins sont à tester sur iPhone réel (§9.4).
   - **Vérification après export :** le fichier produit est relu, son empreinte recalculée, puis il est validé. Si cela échoue, l'app l'annonce, et `lastExportAt` **n'est pas** mis à jour.
2. **Rappel de sauvegarde :**
   - Un bandeau discret apparaît si `lastExportAt` dépasse N jours (7 par défaut, réglable) **et** qu'il y a eu des modifications depuis.
   - Il ne bloque jamais l'utilisation et se masque pour 24 h.
3. **Sauvegarde automatique dans un dossier**, **uniquement si le navigateur le permet** :
   - Elle repose sur l'API File System Access, détectée à l'exécution. Aujourd'hui cela concerne Chrome et Edge sur ordinateur, **pas Safari, pas Firefox, pas iOS**.
   - L'utilisateur choisit un dossier, qui peut être synchronisé par son propre service cloud.
   - L'app y écrit une copie au plus une fois par jour, à l'ouverture ou à la fermeture, et en garde 14.
   - **Le navigateur redemande souvent l'autorisation après un redémarrage.** L'app l'indique (« Sauvegarde auto en pause : autorisation à renouveler ») et ne prétend jamais avoir sauvegardé si l'écriture a échoué.
   - Là où l'API n'existe pas, l'option est **absente**, pas grisée avec une promesse.
4. **Instantanés internes**, créés avant chaque import, restauration ou migration, et conservés au nombre de 3.
   - Ils permettent d'**annuler une opération**.
   - Ils vivent dans le même stockage que les données. **Ce ne sont donc pas des sauvegardes**, et l'interface ne les présente pas comme telles.

### 5.3 Format du fichier

```json
{
  "format": "life-os-export",
  "schemaVersion": 1,
  "appVersion": "1.0.0",
  "exportedAt": "2026-12-21T19:04:11.000Z",
  "deviceId": "…",
  "counts": { "habits": 12, "habitLogs": 3450, … },
  "checksum": { "algo": "SHA-256", "value": "…" },
  "data": { "areas": [], "habits": [], "habitLogs": [], … }
}
```

- L'empreinte est calculée avec `crypto.subtle` sur une **sérialisation canonique** de `data` : clés triées, tables dans un ordre fixe, enregistrements triés par `id`.
- Le fichier contient **tout**, éléments en corbeille compris. Une restauration est donc fidèle.
- Le fichier n'est **pas chiffré** dans le MVP. L'utilisateur en est informé, car il contient son journal.

### 5.4 Restauration vérifiée

1. Lecture du fichier (taille maximale : 50 Mo) et analyse du JSON.
2. Vérification de `format`, de `schemaVersion` (refus si elle est plus récente que l'app) et de l'**empreinte**.
3. Migration des enregistrements vers la version actuelle (fonctions pures, §4.7).
4. Validation Zod de **chaque** enregistrement, puis contrôle d'intégrité complet (§4.7).
5. **Aperçu** : nombre d'éléments par type, période couverte, date de l'export, anomalies éventuelles. L'utilisateur confirme.
6. Création d'un instantané interne de l'état actuel.
7. Remplacement complet dans **une seule transaction** : tout ou rien.
8. **Vérification après coup :** les nombres d'éléments par table sont comparés à l'aperçu, et le contrôle d'intégrité est relancé. En cas d'écart, le retour automatique à l'instantané est proposé.

La fusion de deux bases est **hors MVP**.

### 5.5 Tests de corruption (automatisés à l'étape 1)

| Cas | Résultat attendu |
|---|---|
| Fichier vide, JSON tronqué, JSON invalide, fichier non JSON (image renommée) | Refus clair, base inchangée. |
| Mauvais `format`, `schemaVersion` absente ou future | Refus, avec un message qui indique la cause. |
| Empreinte incorrecte (un caractère modifié dans `data`) | Refus. Une option avancée « importer quand même » existe, avec avertissement et contrôle d'intégrité complet. |
| Champ invalide (date `2026-02-30`, nombre `NaN`, statut inconnu) | Refus, avec la liste des enregistrements fautifs (les 20 premiers). |
| `id` en double ; doublon `[habitId+date]` | Refus. |
| Référence orpheline (HabitLog sans Habit) | Refus. |
| Fichier > 50 Mo | Refus avant lecture. |
| **Échec simulé au milieu de l'écriture** (erreur injectée) | Transaction annulée, base **identique octet pour octet** à l'export d'avant (empreintes égales). |
| Aller-retour : export → import → export | Empreintes identiques. |
| Fichier d'une version précédente (fixture v1 à partir de v2) | Migré, valide, nombres conservés. |

---

## 6. Dates, jour logique, fuseaux **[v2 — refondu]**

### 6.1 Définitions

- **Date civile :** la date du calendrier à l'heure locale de l'appareil.
- **Date logique :** la date civile de *(heure murale actuelle − `dayStartHour` heures)*. `dayStartHour` va de 0 à 6, et **vaut 0 par défaut**. Par défaut, date logique = date civile. Le réglage est proposé aux couche-tard.
- **« Aujourd'hui »** dans l'app = la **date logique**, calculée par un seul fournisseur (`app/today`).

### 6.2 Règles par type de donnée

| Donnée | Date utilisée | Détail |
|---|---|---|
| Habitude (HabitLog.date) | **Logique** | Cochée à 01:30 avec `dayStartHour = 4` : elle compte pour la veille. On peut cocher n'importe quel jour **passé** ; un jour **futur**, jamais. |
| Échéances d'habitude | Logique | L'habitude est-elle prévue ce jour-là ? La réponse se calcule avec la `ScheduleVersion` en vigueur à cette date. |
| Tâche : `plannedDate`, `dueDate` | Choisies par l'utilisateur. « Aujourd'hui » à la création = date logique. | « En retard » signifie `dueDate < aujourd'hui logique`. Les tâches non faites d'un jour passé apparaissent dans « Reste d'hier » : **jamais déplacées en silence**. |
| Bloc horaire de tâche | Date civile + heure murale | Comme un événement. |
| Événement | **Civile** + heure murale | Le calendrier l'affiche à sa date civile, même entre 00:00 et `dayStartHour`. Sur l'accueil, « À venir » est calculé par **instant réel** (les N prochains), ce qui évite toute ambiguïté la nuit. |
| Journal | Logique à la création, modifiable | `createdAt` garde l'instant exact. |
| Poids, activité, note de santé | Logique, modifiable | — |
| Sommeil | **Date civile du réveil** | La durée est calculée sur les **instants réels** dans le fuseau d'enregistrement : coucher 23:00, réveil 07:00 donne 7 h au passage à l'heure d'été et 9 h au passage à l'heure d'hiver. |
| Semaine (bilan, aperçu) | Logique | Elle commence le lundi (réglable : lundi ou dimanche). |

### 6.3 Changement de jour pendant l'utilisation

- « Aujourd'hui » est recalculé quand la page redevient visible ou reprend le focus, et par un minuteur réglé sur la prochaine frontière de jour.
- Une vérification de secours a lieu toutes les 60 s, car les minuteurs sont suspendus quand l'appareil est en veille.
- Un changement de jour **ne modifie aucune donnée**. Il change seulement ce qui est affiché.
- Un formulaire ouvert garde la date qu'il affichait.

### 6.4 Changements d'heure

- L'arithmétique de dates se fait **sur le calendrier** (`addDays`), jamais en ajoutant 24 h en millisecondes.
- Les heures murales inexistantes (02:30 au printemps en France) sont acceptées à la saisie d'un événement, avec un avertissement. Elles sont affichées telles quelles.
- Les heures ambiguës (02:30 à l'automne, qui existe deux fois) restent de simples heures murales, sans conséquence.

### 6.5 Voyage

- La date logique suit le **fuseau actuel de l'appareil**.
- Les données journalières sont des `LocalDate` : elles **ne bougent jamais** quand on change de fuseau.
- Conséquence acceptée et documentée : un vol vers l'ouest peut faire vivre deux fois la même date, et un vol vers l'est peut en faire sauter une. Le jour sauté apparaît comme un jour normal. On peut le compléter ou le marquer « off ».
- **Événements :** ils sont affichés à leur heure murale **d'origine**, avec le fuseau d'origine indiqué si l'appareil est ailleurs (« 14:00 · heure de Paris »). La conversion automatique est hors MVP.

### 6.6 Tests prévus (Vitest avec `TZ` ; Playwright avec `timezoneId` et `page.clock`)

- 01:59 / 02:00 / 04:00 avec `dayStartHour` à 0 et à 4.
- 23:59:59 → 00:00:00 avec l'app ouverte : l'accueil change, aucune donnée ne bouge.
- 31/12 → 01/01 (semaine 53, bilan à cheval sur deux années).
- 29/02/2028.
- Passages à l'heure d'été et d'hiver 2027 en Europe/Paris (28/03 et 31/10) : durée de sommeil, `addDays`, semaine contenant le changement.
- Mêmes tests en America/New_York (dates de changement différentes) et en Pacific/Auckland (hémisphère sud).
- Voyage simulé : cocher à Paris, changer le fuseau en New York puis en Tokyo, vérifier les dates logiques et l'affichage des événements.

**Déjà exécutés :** une partie de ces cas a été vérifiée au niveau des règles, dans 4 fuseaux (§11).

---

## 7. Périmètre du MVP **[v2 — Santé ajoutée]**

### Arbitrages

| Module | Verdict | Raison |
|---|---|---|
| Dashboard + Today | 🔶 **Fusionnés** en « Aujourd'hui » | Ils affichaient la même chose. L'organisation horaire va dans la vue Jour du calendrier. *En attente de décision de l'utilisateur.* |
| Habits | ✅ | Cœur de l'usage quotidien. |
| Calendar | ✅ réduit | Jour, semaine et mois. Sans récurrence, sans glisser-déposer, sans synchronisation externe. |
| Goals | ✅ | Un seul niveau + étapes + indicateurs (§4.4). |
| **Health** | ✅ **minimal [v2]** | Poids, sommeil, activité et notes (§7.1). Le poids peut alimenter un objectif. |
| Journal | ✅ | Simple et fiable. |
| Weekly Reset | ✅ | Donne du sens au reste. |
| Projects | ⏳ Après MVP | Recouvre Objectifs + Tâches. Le schéma est réservé. |
| Insights | ⏳ Après MVP | Utile seulement avec des mois de données. Les statistiques du MVP vivent dans chaque module et dans le bilan. |
| Jardin | 🔶 Simple | Une plante par habitude, 5 stades selon le **total cumulé**. Elle ne régresse jamais. |
| Notifications | ❌ | Pas fiables sans serveur. |

### 7.1 Santé minimale — contenu exact

- **Poids :** une valeur par jour (kg, avec une décimale), une note facultative, l'historique en liste et une courbe SVG simple sur 30, 90 ou 365 jours. **Pas d'IMC, pas d'interprétation.**
- **Sommeil :** heures de coucher et de réveil (durée calculée), qualité de 1 à 5 facultative, note. Affichage de la moyenne sur 7 jours **en heures**, sans jugement (pas de « mauvais sommeil »).
- **Activité :** type (liste personnalisable : marche, course, musculation, vélo…), durée, effort ressenti de 1 à 5, distance facultative, note. Total des minutes par semaine.
- **Notes :** observations libres, alimentation comprise, **en texte**, avec des étiquettes facultatives. **Aucun calcul nutritionnel.**
- **Mention permanente** sur la page : « LIFE OS t'aide à noter et à observer. Il ne pose aucun diagnostic et ne remplace pas un avis médical. »
- Ajout rapide depuis le bouton « + » et depuis l'accueil.

### 7.2 Autres modules — contenu MVP

- **Fondations :**
  - PWA hors ligne ; thèmes jour et soirée ;
  - base + migrations + contrôle d'intégrité ;
  - sauvegardes (§5) ;
  - corbeille ; domaines de vie ; réglages (jour logique, début de semaine, rappel) ;
  - mode démo dans une base séparée, clairement signalé.
- **Aujourd'hui :**
  - salutation et date ; progression du jour **en mots** (« 4 habitudes sur 6 ») et anneau, sans note sur 100 ;
  - habitudes cochables, avec quantités ;
  - tâches (priorités, statut, report en un geste, « Reste d'hier ») ;
  - événements à venir ; 3 objectifs actifs ; ruban de 7 jours ; journal du jour ; saisie santé rapide.
- **Habitudes :**
  - créer, modifier (avec historique des fréquences), archiver, supprimer, réordonner ;
  - fréquences quotidienne, jours précis, X par semaine, X par mois ;
  - cible oui/non ou quantité ; jour « off » ;
  - grille d'historique modifiable ;
  - série souple + régularité sur 30 jours + total cumulé ; plante.
- **Calendrier :** vues jour, semaine et mois ; événements ; tâches datées et blocs horaires ; filtre par domaine ; lien vers un objectif.
- **Objectifs :** horizon, échéance, motivation, statut ; étapes ; indicateur (§4.4) ; habitudes et tâches liées ; révisions ; clôture « atteint » ou « libéré ».
- **Journal :** entrées avec sauvegarde automatique ; questions guidées facultatives ; humeur facultative ; historique ; recherche plein texte ; liens vers des objectifs.
- **Bilan hebdo :**
  - 8 étapes ; les étapes 1 à 3 sont pré-remplies, avec un résumé santé facultatif ;
  - brouillon puis clôture avec instantané figé ;
  - historique ; priorités transformables en tâches ;
  - « Préparer pour Claude ».

---

## 8. Collaboration IA **[v2]**

### 8.1 MVP : « Préparer pour Claude » (sans API, 0 €)

- Disponible dans le bilan hebdo, et plus tard sur un objectif.
- Le bouton génère un **texte structuré** :
  - le contexte de la semaine (habitudes : taux et jours manqués ; objectifs : progression ; tâches faites et restantes) ;
  - les réponses du bilan ;
  - une question précise, choisie dans une petite liste (« aide-moi à ajuster mes habitudes », « prépare ma semaine »…).
- **Aperçu modifiable avant copie.** L'utilisateur voit exactement ce qui sera partagé.
- Le **journal et la santé sont exclus par défaut**. Une case permet de les inclure explicitement.
- L'utilisateur copie le texte et le colle lui-même dans claude.ai. Il peut ensuite coller la réponse de Claude dans un champ « Réponse de l'IA », enregistré avec le bilan comme une simple note.
- **Ce n'est pas une communication automatique.** Claude ne voit rien sans copier-coller volontaire. Aucune réponse n'arrive en temps réel, et rien ne tourne en arrière-plan.

### 8.2 Architecture préparée

- `ai/context/` : fonctions pures *données → texte*, testées. Elles limitent la taille du texte et ne prennent que le nécessaire.
- `ai/provider.ts` : interface `AIProvider { run(task, context): Promise<string> }`. Sa seule implémentation MVP est `ClipboardProvider` (copier, puis coller la réponse).

### 8.3 Évolution facultative (hors MVP, sur décision future)

- Un fournisseur « API Claude avec ma propre clé » : **désactivé par défaut**, coûts à la charge de l'utilisateur, clé stockée localement avec un avertissement explicite. Le texte envoyé est le même que dans l'aperçu.
- Il faudra vérifier la faisabilité technique et la sécurité au moment voulu. Aucune promesse n'est faite à ce stade.
- **Toutes les fonctions restent utilisables sans IA.**

### 8.4 À ne pas confondre

Le canal `coordination/` entre ChatGPT et Claude Code sert **au développement**. Il ne fait pas partie de l'application, et il est lui aussi asynchrone : il ne réveille pas Claude.

---

## 9. Design system **[v2 : contrastes corrigés, polices, mobile]**

> La direction s'inspire de Softhour Planner, d'après la description de l'utilisateur : le site n'était pas accessible depuis l'environnement de développement. Un aperçu se trouve dans `docs/design-preview.html`. **Ce fichier d'aperçu charge Google Fonts pour la démonstration. L'application, elle, ne le fera pas** (§9.3).

### 9.1 Intention

« Un carnet en papier, posé sur une table en bois, près d'une plante. » Calme, chaleureux, lisible.

### 9.2 Couleurs

Thème **Jour** :

| Jeton | Hex | Usage | Contraste (vérifié) |
|---|---|---|---|
| `bg` crème | `#F6F1E7` | Fond | — |
| `surface` blanc cassé | `#FCFAF5` | Feuilles, champs, fenêtres | — |
| `sunken` beige | `#EEE7DA` | Zones en retrait, cases vides | — |
| `line` | `#E2D8C6` | Filets décoratifs | décoratif |
| `ink` | `#3B3129` | Texte principal | 11,3:1 |
| `ink-soft` **[v2 : #75685A → #6F6254]** | `#6F6254` | Texte secondaire | 5,3:1 sur bg · 4,8:1 sur sunken |
| `sage` | `#5A6E50` | Accent, boutons, focus | 4,9:1 ; texte du bouton 5,3:1 |
| `sage-deep` **[v2 : nouveau]** | `#4D6044` | Texte sur `sage-soft` | 5,3:1 |
| `sage-mid` **[v2 : #8A9B7E → #768A6B]** | `#768A6B` | Bord des cases vides, barres de progression | 3,3:1 sur bg, 3,0:1 sur sunken (≥ 3:1 exigé pour les éléments d'interface) |
| `sage-soft` | `#DDE4D5` | Fond d'élément accompli ou sélectionné | — |
| `clay` | `#9A5240` | Erreurs, suppression | 5,1:1 |
| `honey` | `#86693F` | Priorité haute | 4,5:1 |

Thème **Soirée** :
- `bg #23211D`, `surface #2B2924`, `ink #ECE5D8` (12,8:1), `ink-soft #ADA393` (6,5:1) ;
- `sage #A3B596` (7,4:1), `sage-deep #B7C7AA` sur `sage-soft #38402F` (6,1:1), `sage-mid #7F906F` (4,7:1) ;
- `clay #D99A86`, `honey #D2B27C`.

La v1 comportait **deux défauts**, détectés par les contrôles et corrigés :
- texte doux sur beige : 4,40:1 ;
- texte sauge sur sauge pâle : 4,27:1.

Le sauge moyen (2,6:1) était aussi insuffisant pour le bord d'une case.

**Domaines de vie :** 8 teintes désaturées, toujours accompagnées d'un nom ou d'une icône. La couleur n'est jamais le seul indicateur.

### 9.3 Typographie et auto-hébergement effectif **[v2]**

- **Titres :** Fraunces, variable, avec l'axe « SOFT ». **Interface :** Figtree. **Corps du journal :** Fraunces.
- Échelle : 13 · 15 · 17 (base) · 20 · 24 · 32 · 40. Interlignage de 1,55 pour le texte, 1,15 pour les titres. Chiffres tabulaires pour les heures.
- **Mise en œuvre :**
  - Les polices viennent des paquets `@fontsource` (licence OFL), **embarquées dans la build** et servies depuis la même origine que l'app. Le Service Worker les met en cache.
  - Si le paquet de Fraunces n'expose pas l'axe SOFT, les fichiers `.woff2` officiels (OFL) seront sous-ensemblés et placés dans `public/fonts/`. À trancher à l'étape 1.
  - Sous-ensembles latin + latin-ext (français complet).
  - **Budget : au plus 250 Ko de polices** au total.
  - `font-display: swap` et polices système de repli définies.
- **Garanties vérifiables :**
  - En-tête de sécurité CSP `font-src 'self'` : toute police externe est **bloquée** par le navigateur.
  - Test Playwright qui échoue si **une seule requête** part vers un domaine autre que celui de l'app (polices, scripts, analytics).
  - Test hors ligne : l'app, lancée sans réseau, affiche bien Fraunces et Figtree (police calculée vérifiée).

### 9.4 Mobile et iPhone **[v2]**

**Automatisé (Playwright/Chromium)**, avec les profils iPhone SE (375 px), iPhone 15 (393 px), Pixel 7 et une tablette :
- pas de défilement horizontal ;
- cibles tactiles ≥ 44 px ;
- barre de navigation non masquée ;
- feuilles d'édition utilisables ;
- captures de chaque écran à chaque étape.

**Limite assumée :** c'est une **simulation** dans Chromium, pas Safari. WebKit n'est pas disponible dans l'environnement.

**Contraintes iOS intégrées dès la conception :**
- marges de sécurité `env(safe-area-inset-*)` (encoche, barre d'accueil) ;
- hauteur en `100dvh` ;
- champs de saisie à 16 px minimum, pour éviter le zoom automatique ;
- feuilles qui restent visibles quand le clavier s'ouvre ;
- pas de dépendance au survol ;
- mode `standalone`, couleur de barre d'état, icône `apple-touch-icon`.

**Checklist manuelle sur iPhone réel**, à faire par l'utilisateur, ~15 min par étape. Elle est consignée dans `docs/TESTS-IPHONE.md` (créé à l'étape 1) :
1. Ajouter à l'écran d'accueil, puis lancer l'app.
2. Mode avion : l'app s'ouvre et les données sont présentes.
3. Créer une habitude, la cocher, fermer complètement l'app, la rouvrir : la donnée persiste.
4. Export : le menu de partage propose « Enregistrer dans Fichiers ». Réimporter ce fichier.
5. Clavier ouvert sur une feuille d'édition : le champ reste visible.
6. Encoche et barre d'accueil : rien n'est masqué.
7. Thème sombre du système, réduction des animations et grande taille de texte.
8. *Test long* : ne pas ouvrir l'app pendant 8 jours, puis vérifier les données.

### 9.5 Espace, formes, mouvement, ton

- **Espacement :** grille de 4 px. Les sections sont séparées par l'espace et des filets, **pas par des cartes**.
- **Coins arrondis :** 8, 14 et 22 px, et cercle.
- **Ombres :** une seule, diffuse et chaude, pour ce qui flotte.
- **Mouvement :** 120 à 240 ms, réservé au retour d'action. `prefers-reduced-motion` est respecté.
- **Ton :** doux et non culpabilisant (« Pas encore », « Journée au repos »). **Aucun score de valeur personnelle.**
- **Accessibilité :**
  - texte en AA, éléments d'interface à 3:1 ;
  - focus visible (anneau sauge de 2 px) ;
  - navigation complète au clavier ;
  - étiquettes pour lecteurs d'écran ;
  - fenêtres Radix.

---

## 10. Risques techniques

| # | Risque | Gravité | Parade |
|---|---|---|---|
| 1 | Perte de données (effacement par le navigateur, appareil perdu, désinstallation) | 🔴 | §5 : sauvegarde = fichier externe, rappel, sauvegarde automatique si disponible, indicateur honnête. |
| 2 | Pas de synchronisation | 🟠 | Un appareil principal. Modèle prêt (UUID, `updatedAt`, `deletionId`). |
| 3 | Dates : jour logique, changements d'heure, voyage | 🟠 | §6 + tests dans 4 fuseaux. |
| 4 | Migrations sur des années | 🟠 | §4.7 : fonctions pures, fixtures, instantané, refus des versions futures. |
| 5 | Import corrompu | 🟡 | §5.4–5.5. |
| 6 | Différences iOS non détectées par les tests automatisés | 🟠 | Contraintes intégrées + checklist sur iPhone réel. |
| 7 | Périmètre qui gonfle (la Santé s'ajoute) | 🟠 | Santé strictement limitée à §7.1. Tout ajout passe par l'INBOX et une décision. |
| 8 | Look générique | 🟡 | Jetons propres, captures à chaque étape. |
| 9 | Performances après 5 ans | 🟢 | ~18 000 HabitLog + ~2 000 mesures : trivial avec des index. Journal chargé par pages. |
| 10 | Confidentialité des exports (journal en clair) | 🟡 | L'avertissement est affiché. Chiffrement optionnel après le MVP. |

---

## 11. Plan de développement

| Étape | Contenu | Résultat |
|---|---|---|
| **0. Conception** (v2) | Ce document + contrôles de cohérence | Seconde revue ChatGPT, puis validation de l'utilisateur |
| **1. Fondations** | Projet Vite/TS, jetons et polices auto-hébergées, composants de base, navigation, Dexie + schémas + dépôts + intégrité + migrations, **sauvegardes complètes avec tests de corruption**, corbeille, réglages, PWA, test « aucune requête externe », CI | Coquille installable et fiable |
| **2. Habitudes + Aujourd'hui** | Moteur de dates et de fréquences (tests multi-fuseaux), habitudes, accueil, tâches, ajout rapide, passage de minuit | Premier usage quotidien |
| **3. Calendrier + Objectifs** | Vues, événements, blocs horaires ; objectifs, étapes, indicateurs, révisions | — |
| **4. Santé + Journal** | §7.1 ; journal, recherche, questions guidées ; poids relié aux objectifs | — |
| **5. Bilan hebdo + IA copier-coller** | 8 étapes, instantanés, « Préparer pour Claude » | MVP complet |
| **6. Validation v1.0** | Accessibilité, responsive, hors ligne, import/export, performances, checklist iPhone, documentation | v1.0 |
| 7+. Après MVP | Projects, Insights, jardin complet, récurrence, import .ics, synchronisation, API IA optionnelle, chiffrement des exports | Selon l'usage réel |

Je recommande 2 à 3 semaines d'usage réel après l'étape 2.

### Contrôles de cohérence déjà exécutés sur cette conception

`docs/verifications/run-checks.sh` lance `conception-checks.mjs`, sans dépendance, dans 4 fuseaux : Europe/Paris, America/New_York, Pacific/Auckland et UTC. Les contrôles couvrent :
- la formule de progression (§4.4) : montée, descente, hors plage dans les deux sens, cible atteinte, absence de mesure, `baseline = target`, cible modifiée, décimales ;
- la date logique à 02:00 et 04:00, le passage de minuit, le 31/12 → 01/01 ;
- `addDays` sur les deux changements d'heure 2027, le 29/02/2028 et une semaine complète en mars ;
- la durée de sommeil au passage à l'heure d'été et d'hiver (Paris), l'heure inexistante ;
- la date d'un même instant dans 3 fuseaux (voyage) ;
- les contrastes WCAG de tous les jetons texte (≥ 4,5) et des éléments d'interface (≥ 3).

Ces contrôles valident **les règles**, pas l'application, qui n'existe pas encore. Les tests réels seront écrits avec le code.

---

## 12. Décisions attendues de l'utilisateur

1. **Vite au lieu de Next.js**, pas de Recharts dans le MVP.
2. **Fusion Dashboard + Today** en « Aujourd'hui ».
3. **Santé minimale dans le MVP** (§7.1), à la demande de la revue ChatGPT. Projects et Insights après le MVP.
4. **Un appareil principal** dans le MVP. Lequel : téléphone (iPhone ?) ou ordinateur ? La réponse change la priorité des tests.
5. **`dayStartHour` par défaut** : 0 (minuit, proposé) ou une autre heure ?
6. **Dépôt dédié** : décision reportée, comme demandé.
7. **Tutoiement** (proposé) ou vouvoiement.
8. Palette et typographie de l'aperçu.

## 13. Journal des révisions

- **v1 (21/12/2026)** : première conception.
- **v2 (21/12/2026)** : traitement des 7 points de la revue ChatGPT.
  - Sauvegardes : §5 réécrit (persistance, PWA et sauvegarde distinguées ; export vérifié ; sauvegarde automatique seulement si l'API existe ; restauration vérifiée ; tests de corruption).
  - Santé minimale ajoutée au MVP (§7.1, entités Measurement, SleepLog, ActivitySession, HealthNote).
  - Règles de dates précisées (§6).
  - Formule de progression formalisée (§4.4) + `GoalRevision`.
  - Intégrité : champs transversaux sur toutes les entités, `deletionId`, clés uniques, références, restauration, migrations (§4).
  - IA : §8 précisé, aucune communication en temps réel.
  - Design : contrastes corrigés après contrôle, auto-hébergement des polices vérifiable, tests mobile et iPhone (§9).
  - Plan : 6 étapes, avec Santé à l'étape 4.
