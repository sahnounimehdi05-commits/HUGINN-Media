# LIFE OS — Dossier de conception

> **Version 3**, 21 décembre 2026. Révision après la **seconde** revue de ChatGPT (`coordination/INBOX.md`).
> **Statut : VALIDÉE par l'utilisateur le 01/01/2027** (réponse « validé » aux propositions du §12). Le développement de l'étape 1 commence sur cette base.
> Les points revus en v2 sont marqués **[v2]**, ceux revus en v3 **[v3]**. Le journal des changements se trouve à la fin (§13).

---

## 0. Résumé

| Question | Réponse courte |
|---|---|
| Faisable à 0 € ? | **Oui.** Tout tourne dans le navigateur, avec un hébergement statique gratuit et aucune API payante. |
| Stack | **Vite + React + TypeScript + Tailwind v4 + composants Radix/shadcn retravaillés + Dexie (IndexedDB) + Zod + date-fns + PWA.** Next.js et Recharts sont écartés du MVP (§2). |
| Plus gros risque | **La perte de données.** **[v2]** Le stockage du navigateur n'est jamais une sauvegarde. Seule une copie *hors du navigateur* protège. **[v3]** Un fichier généré n'est pas une copie conservée : l'app distingue « fichier généré » et « sauvegarde confirmée » (§5). |
| Plus grosse limite | Pas de synchronisation entre appareils dans le MVP. Le modèle de données y est préparé (§4). |
| Arbitrages de périmètre | Dashboard et Today fusionnés en « Aujourd'hui ». **[v2] Santé minimale ajoutée au MVP.** **[v3] Préparation du DCG couverte dans le MVP** avec les objectifs, les étapes, les tâches et le calendrier, plus une petite extension « étape d'examen » (§7.3). Projects et Insights après le MVP. Pas de notifications. Jardin d'habitudes en version simple. |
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
- **[v3]** `Instant` = horodatage ISO 8601 UTC (`"2027-01-10T06:00:00.000Z"`). C'est un point unique dans le temps, sans aucune ambiguïté. Il est utilisé dès qu'une **durée** doit être calculée (sommeil).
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
                areaId?, goalId?, milestoneId?, completedAt?, order,      // [v3] projectId retiré (§4.5)
                checklist?: { id, text, done }[]
Event           title, notes?, location?, date: LocalDate, allDay: boolean,
                start?: WallTime, end?: WallTime, endDate?: LocalDate, timeZone: string (IANA),
                areaId?, goalId?, milestoneId?, recurrence: null  // [v3] projectId retiré, milestoneId ajouté ; validations §6.4

// ── Objectifs ───────────────────────────────────────────
Goal            title, why?, horizon:'short'|'medium'|'long',
                status:'active'|'paused'|'achieved'|'released', areaId?,
                startDate: LocalDate, targetDate?: LocalDate,
                progressMode:'milestones'|'metric'|'manual',
                metric?: { unit, baseline, target, source:'checkins'|'weight', decimals:0..2 },
                closedAt?, closingNote?
Milestone       goalId, title, dueDate?, doneAt?, order,
                kind: 'step' | 'exam',                         // [v3] 'exam' = étape validée par une épreuve (ex. une UE du DCG)
                attempts?: ExamAttempt[]                       // [v3] seulement si kind = 'exam'
ExamAttempt     { id, session: string, date?: LocalDate,      // [v3] inclus DANS la Milestone (pas une table)
                  outcome: 'planned'|'passed'|'failed'|'absent', score?: number, scoreMax?: number, note? }
GoalCheckin     goalId, date: LocalDate, value: number, note?   // mesures (mode metric) ou % (mode manual)
GoalRevision    goalId, date: LocalDate, field:'baseline'|'target'|'unit'|'progressMode',
                from, to, reason?                                 // trace des changements (§4.4)

// ── Santé (MVP minimal) ─────────────────────────────────
Measurement     kind:'weight', date: LocalDate, value (kg, 20..400), note?
SleepLog        bedtimeAt: Instant, wakeAt: Instant, timeZone: string (IANA),   // [v3] instants réels, non ambigus
                date: LocalDate (= date civile du réveil dans timeZone, dérivée),
                durationMin (dérivée de wakeAt − bedtimeAt, recalculée à chaque modification),
                quality?: 1..5, note?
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

// ── Après MVP : PAS de table ni de champ dans le MVP [v3] ─
// Project (title, description, status, priority, dates, areaId?, goalId?, notes) sera ajouté par une
// migration, avec Task.projectId et Event.projectId, quand le module existera (§4.5).

// ── Système ─────────────────────────────────────────────
Settings        displayName?, weekStartsOn: 1|7, dayStartHour: 0..6, theme, backupReminderDays,
                backup: {                                            // [v3] voir §5.2
                  lastExportGeneratedAt?: Instant,                   // fichier produit et relu, PAS une preuve de conservation
                  lastBackupConfirmedAt?: Instant,                   // copie externe confirmée
                  confirmedVia?: 'user' | 'auto-folder',
                  changesSinceConfirmed: number,
                  auto: { enabled, status: 'unsupported'|'off'|'ok'|'needs-permission'|'error',
                          folderName?, lastSuccessAt?, lastError? } }
Meta            schemaVersion, deviceId, installedAt
```

**[v3]** Le type `LocalDateTime` de la v2 est supprimé. Une heure murale seule (`date` + `WallTime` + `timeZone`) ne désigne pas toujours un instant unique (§6.4). Elle reste utilisée pour les **événements**, qui sont des repères d'agenda. Pour les **durées**, on stocke des `Instant`.

### 4.3 Clés uniques, index et suppression douce **[v3 — précisé]**

**Principe.** Un index unique IndexedDB/Dexie s'applique à **toutes** les lignes, y compris celles qui ont un `deletedAt`. On ne peut donc jamais créer une seconde ligne avec la même clé, même si la première est en corbeille. Le dépôt **réutilise** alors la ligne existante, selon les règles ci-dessous. Seule une **purge** libère la clé.

| Entité | Clé unique | Saisie alors qu'une ligne **active** existe | Saisie alors que la ligne est **en corbeille** | Après purge |
|---|---|---|---|---|
| `HabitLog` | `[habitId + date]` | Cocher/décocher **bascule la même ligne**. Décocher pose `deletedAt` (sans `deletionId`), ce qui **n'apparaît pas** dans la corbeille. Recocher remet `deletedAt = null` et écrase `value`, `status` et `note`. | Impossible depuis l'interface : un HabitLog n'est en corbeille qu'avec son habitude, qui n'est alors plus affichée. Restaurer l'habitude restaure ses lignes (même `deletionId`). | — (purgé avec l'habitude) |
| `Measurement` (poids) | `[kind + date]` | L'app demande un choix : **« Remplacer 82,4 kg par 82,1 kg ? »** ou Annuler. Remplacer écrase `value` et `note` dans la **même ligne** (même `id`). **L'ancienne valeur est perdue** : elle est affichée dans la confirmation, et une annulation reste possible 10 s, en mémoire seulement. | L'app demande : **« Une mesure de ce jour est dans la corbeille (82,4 kg) : la restaurer, ou la remplacer par 81 kg ? »** *Restaurer* : restauration normale. *Remplacer* : même ligne, nouvelle valeur, `deletedAt = null`, et elle **disparaît de la corbeille**. L'ancienne valeur est perdue, ce qui est annoncé. | Nouvelle ligne, nouvel `id`. |
| `SleepLog` | `date` (date de réveil) | Même règle que le poids (« Remplacer la nuit du 10/01 ? »). | Même règle que le poids. | Nouvelle ligne. |
| `WeeklyReview` | `weekStart` | Il n'y a jamais de deuxième bilan : on **rouvre** le bilan existant (brouillon, ou bilan clos que l'on peut modifier explicitement). | « Le bilan de cette semaine est dans la corbeille : le restaurer, ou recommencer à zéro ? » *Recommencer* réutilise la ligne : champs remis à vide, instantané supprimé, sortie de corbeille. **Le contenu supprimé est perdu**, ce qui demande une confirmation explicite. | Nouvelle ligne. |
| `Area` | `name` (sans casse, parmi les éléments **non supprimés**) | Refus : « Ce domaine existe déjà ». | Proposition de restaurer le domaine en corbeille. Sinon, autre nom. | — |
| Autres | aucune | — | — | — |

Index non uniques : `date`, `plannedDate`, `dueDate`, `goalId`, `milestoneId`, `habitId`, `deletedAt`, `updatedAt`.

Ces règles sont exécutées par une **simulation** en mémoire (§11.2, groupe « unicité »). Le comportement réel de Dexie sera vérifié par des tests sur IndexedDB (`fake-indexeddb`) à l'étape 1.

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

### 4.5 Références **[v3 — complété]**

| Type | Lien | Règle à l'écriture | Cible en corbeille | Cible restaurée | Cible purgée |
|---|---|---|---|---|---|
| **Composition** | HabitLog→Habit · Milestone→Goal · GoalCheckin→Goal · GoalRevision→Goal | Le parent doit exister et être actif. | L'enfant part en corbeille **avec** le parent (même `deletionId`). | Les enfants portant ce `deletionId` sont restaurés. | Purge en cascade. |
| **Association** | Habit→Goal · Habit→Area · Task→Goal · Task→Area · **Task→Milestone** · Event→Goal · Event→Area · **Event→Milestone** · Goal→Area · JournalEntry.goalIds[] | La cible doit exister et être active. Pour une Milestone, il faut aussi que **son objectif** soit actif. | Le lien est **conservé** mais masqué (« sans objectif », « sans étape »). | Le lien réapparaît. | `null`, ou retrait du tableau. |
| Inline | `ExamAttempt` dans Milestone · `checklist` dans Task · `prompts` dans JournalEntry | Validés avec leur enregistrement parent. | Suivent leur parent (même ligne). | idem | idem |

**[v3] `Task → Project` : retiré du MVP.** `Task.projectId` et `Event.projectId` **n'existent pas** dans le schéma v1. Un champ qui pointe vers une table inexistante créerait des références invérifiables. Ils seront ajoutés par une migration, avec la table `Project` et les règles d'association ci-dessus, quand le module existera. Un import contenant `projectId` est **refusé** en v1, car le champ est inconnu du schéma strict.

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

### 4.8 Fréquences d'habitudes, périodes, régularité et série **[v3 — nouveau]**

**Vocabulaire.**
- Une *période* est un jour (fréquences `daily` et `weekdays`), une semaine (`perWeek`, qui commence selon `weekStartsOn`) ou un mois civil (`perMonth`).
- Un *segment* est la partie d'une période couverte à la fois par une `ScheduleVersion` et par la vie de l'habitude (entre `startDate` et l'archivage).

**Jour réussi.** Un jour est réussi s'il porte un `HabitLog` actif avec `status = 'done'` et :
- pour une cible oui/non : sans autre condition ;
- pour une cible en quantité : `value ≥ amount`. En dessous, le jour est **partiel** : affiché comme tel, mais non réussi.

**Jour « off ».** Un `HabitLog` avec `status = 'skipped'` marque un jour **neutre** : il n'est ni attendu, ni manqué.

**Cible d'un segment.**
- `daily` : chaque jour est un segment de cible 1. Un jour off a une cible de 0.
- `weekdays` : seuls les jours listés sont des segments, de cible 1 (0 s'ils sont off). Un jour non listé mais réussi compte dans le **total** et n'influence ni la régularité ni la série.
- `perWeek` / `perMonth` (X fois) : `cible = min(jours disponibles, arrondi(X × jours disponibles ÷ jours de la période))`.
  - Les *jours disponibles* sont ceux du segment qui ne sont pas off.
  - L'arrondi se fait au plus proche, les demis vers le haut.
  - Le nombre de réussites compte tous les jours réussis du segment.

**Périodes incomplètes.** La même formule s'applique à une habitude créée en cours de semaine, archivée en cours de mois, ou dont la fréquence change en cours de période :

| Exemple (vérifié, §11.2) | Cible |
|---|---|
| 3×/semaine, créée un jeudi (4 jours restants) | arrondi(3 × 4/7 = 1,71) = **2** |
| 3×/semaine, 1 jour off | arrondi(3 × 6/7 = 2,57) = **3** |
| 3×/semaine, 4 jours off | arrondi(3 × 3/7 = 1,29) = **1** |
| 3×/semaine, semaine entière off | **0** : la période est neutre |
| 10×/mois, créée le 15/02/2027 (14 jours sur 28) | arrondi(10 × 14/28) = **5** |
| Passage de 3×/semaine à « tous les jours » un mercredi | lundi-mardi : arrondi(3 × 2/7 = 0,86) = **1** ; puis 1 par jour |

**Changement de fréquence.**
- Une nouvelle `ScheduleVersion` prend effet à sa date `from`. Par défaut c'est aujourd'hui, mais elle peut être choisie, y compris dans le passé, après confirmation.
- Les périodes **antérieures** gardent leur ancienne règle.
- La période à cheval est découpée en segments, comme ci-dessus.
- Le bilan hebdomadaire lit les segments de la semaine : il reflète donc exactement le changement.

**Période en cours.** Elle n'est ni réussie ni manquée tant qu'elle n'est pas terminée. Elle compte dans la régularité et dans la série **seulement si elle est déjà réussie**. Exemple : aujourd'hui pas encore coché, c'est « en attente », pas un échec.

**Indicateurs.**
- **Régularité sur 30 jours** = Σ min(réussites, cible) ÷ Σ cible, sur les segments comptés qui se terminent dans les 30 derniers jours. S'il n'y a aucune cible, l'indicateur vaut `null` (« pas encore de données »), jamais 0 %.
- **Série** = nombre de segments réussis consécutifs, en partant du plus récent :
  - les segments neutres (cible 0) sont ignorés : ils ne cassent pas la série et ne l'augmentent pas ;
  - un segment terminé et manqué arrête la série.
- **Meilleure série** et **total cumulé** des jours réussis : **ils ne diminuent jamais** quand on manque un jour.
- **Présentation :** la régularité et le total sont mis en avant. La série est secondaire, pour ne pas punir un jour manqué. Une série « avec joker » pourra venir après le MVP.

## 5. Sauvegardes et protection des données **[v2 — refondu]**

### 5.1 Trois choses différentes, à ne jamais confondre

| Mécanisme | Ce qu'il fait | Ce qu'il **ne fait pas** |
|---|---|---|
| **Stockage persistant** (`navigator.storage.persist()`) | Demande au navigateur de ne pas effacer les données **automatiquement** en cas de manque d'espace. Le navigateur peut **refuser**, et l'app affiche le résultat. | Il ne protège pas contre « Effacer les données de navigation », la perte ou la réinitialisation de l'appareil, la désinstallation, ni un bug. |
| **Installation PWA** | Sur Safari/iOS, une app installée sur l'écran d'accueil échappe à la règle d'effacement après 7 jours sans visite. Ailleurs, elle aide le navigateur à accorder le stockage persistant. | **Ce n'est pas une sauvegarde.** Désinstaller l'app supprime ses données. |
| **Sauvegarde** = un fichier **hors du navigateur** | C'est la **seule** protection réelle contre la perte. | — |

L'interface ne dira jamais « vos données sont protégées » parce que l'app est installée.

**[v3] Générer un fichier n'est pas encore le conserver.** Après un export, l'app sait que le fichier a été **produit et relu**. Elle ne sait pas si l'utilisateur l'a enregistré : sur iOS, la feuille de partage ne dit pas où le fichier est allé. L'app affiche donc deux informations distinctes :
- **« Dernière sauvegarde confirmée : il y a 3 jours (par toi) »**, ou « (dossier "LifeOS-backups") » pour la sauvegarde automatique ;
- **« Dernier fichier généré : aujourd'hui 10:04 »**, accompagné de « Modifications depuis la dernière sauvegarde confirmée : 42 ».

**Données locales non chiffrées.** Local-first ne veut pas dire chiffré. Les données sont lisibles par quiconque accède au profil du navigateur ou à l'appareil déverrouillé. Le fichier d'export est en clair lui aussi. C'est un choix assumé pour le MVP, indiqué dans Réglages.

### 5.2 Ce qui est prévu **[v3 — réécrit]**

1. **Export manuel**, toujours disponible.
   - Il produit `life-os-AAAA-MM-JJ-HHmm.json`, via le menu de partage sur iOS (Web Share API avec fichier) si c'est possible, sinon par téléchargement.
   - **Vérification après génération :** le contenu produit est relu, son empreinte recalculée, puis il est validé. En cas d'échec, l'app l'annonce, et `lastExportGeneratedAt` **n'est pas** mis à jour.
   - Le succès met à jour **uniquement** `lastExportGeneratedAt`.
2. **Confirmation de conservation.** Juste après l'export, l'app demande : **« As-tu bien enregistré le fichier (Fichiers, disque, cloud) ? »**
   - *Oui, il est enregistré* : `lastBackupConfirmedAt` est mis à jour, `confirmedVia = 'user'`, et le compteur de modifications revient à 0.
   - *Pas encore* : rien n'est confirmé.

   La question ne revient pas avant le prochain export. C'est une **déclaration** de l'utilisateur, pas une preuve, et le libellé dit « confirmée par toi ».
3. **Rappel :**
   - Il se fonde sur **`lastBackupConfirmedAt`**, jamais sur le fichier généré.
   - Un bandeau discret apparaît si la dernière sauvegarde confirmée date de plus de N jours (7 par défaut) **et** qu'il y a eu des modifications depuis, ou s'il n'y en a jamais eu.
   - Il ne bloque jamais l'utilisation et se masque pour 24 h.
4. **Sauvegarde automatique dans un dossier : opportuniste, seulement si l'API existe.**
   - **Disponibilité :** API File System Access, détectée à l'exécution. Aujourd'hui, Chrome et Edge sur ordinateur. **Pas Safari, Firefox ni iOS.** Là où l'API manque, l'option est **absente**.
   - **Déclenchement, uniquement quand l'app est ouverte et active :**
     - au lancement et au retour au premier plan, si la dernière réussite date de plus de 24 h ;
     - pendant l'utilisation, après 50 modifications depuis la dernière réussite (regroupées, au plus une écriture toutes les 2 minutes).
   - **Aucune écriture n'est tentée à la fermeture ni en arrière-plan** : ces moments ne sont pas fiables sur le Web, et une fermeture brutale peut survenir.
   - **Écriture :**
     - vérification de l'autorisation (`queryPermission`) ; si elle n'est plus valide, état `needs-permission` et rien n'est écrit ;
     - écriture d'un **nouveau** fichier horodaté par un flux d'écriture. Selon la spécification, le contenu n'est visible qu'à la fermeture du flux, ce qui sera vérifié par un test réel dans Chrome à l'étape 1 ;
     - relecture du fichier et contrôle de l'empreinte ;
     - **seulement ensuite**, l'écriture est un succès : `lastBackupConfirmedAt` et `confirmedVia = 'auto-folder'` sont mis à jour.
   - Rotation : les 14 derniers fichiers sont conservés.
   - **Échecs :**
     - autorisation refusée ou expirée : état `needs-permission`, message « Sauvegarde auto en pause : autorisation à renouveler » ;
     - écriture interrompue ou erreur disque : état `error`, avec le message.

     Dans tous ces cas, **la date de dernière sauvegarde confirmée ne bouge pas**, et le compteur de modifications continue d'augmenter.
   - **Limite :** l'app confirme que le fichier est dans le **dossier local**. Elle ne peut pas savoir si un service cloud l'a ensuite synchronisé.
5. **Instantanés internes**, avant un import, une restauration ou une migration (3 conservés). Ils servent à **annuler**. Ils vivent dans le même stockage : **ce ne sont pas des sauvegardes**.

**Fenêtre de perte possible (à afficher honnêtement).**
- Tout ce qui a été modifié depuis `lastBackupConfirmedAt` est **à risque** : c'est le compteur « modifications depuis la dernière sauvegarde confirmée ».
- Avec la sauvegarde automatique fonctionnelle et un usage quotidien, la fenêtre est d'environ **24 h ou 50 modifications**, **plus** ce qui est fait depuis la dernière ouverture active, puisque rien n'est écrit à la fermeture.
- **Il n'existe pas de borne théorique maximale** : si l'app n'est pas rouverte sur un navigateur compatible, si l'autorisation expire, ou si l'utilisateur n'exporte jamais, la fenêtre grandit sans limite. C'est pour cela que le rappel existe.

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
| **[v3]** Champ inconnu (ex. `projectId` en v1) | Refus, schéma strict. |
| **[v3]** Sauvegarde automatique : autorisation refusée, expirée, écriture interrompue (handle de fichier simulé) | État `needs-permission` ou `error` ; `lastBackupConfirmedAt` inchangé ; aucun fichier partiel laissé ; le compteur de modifications continue. |
| **[v3]** Export généré puis « Pas encore » | `lastExportGeneratedAt` mis à jour, `lastBackupConfirmedAt` inchangé, rappel toujours actif. |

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
| Sommeil **[v3]** | **Date civile du réveil**, dérivée de `wakeAt` dans `timeZone` | On saisit date + heure + fuseau (celui de l'appareil par défaut). Ces valeurs sont **converties explicitement en `Instant`** à l'enregistrement (§6.4). La durée vaut `wakeAt − bedtimeAt` et elle est **recalculée** à chaque modification. Exemples vérifiés : coucher 23:00, réveil 07:00 donne 7 h au passage à l'heure d'été et 9 h au passage à l'heure d'hiver. |
| Semaine (bilan, aperçu) | Logique | Elle commence le lundi (réglable : lundi ou dimanche). |

### 6.3 Changement de jour pendant l'utilisation

- « Aujourd'hui » est recalculé quand la page redevient visible ou reprend le focus, et par un minuteur réglé sur la prochaine frontière de jour.
- Une vérification de secours a lieu toutes les 60 s, car les minuteurs sont suspendus quand l'appareil est en veille.
- Un changement de jour **ne modifie aucune donnée**. Il change seulement ce qui est affiché.
- Un formulaire ouvert garde la date qu'il affichait.

### 6.4 Changements d'heure **[v3 — règles de saisie définies]**

- L'arithmétique de dates se fait **sur le calendrier** (`addDays` sur des `LocalDate`), jamais en ajoutant 24 h en millisecondes.
- **Conversion heure murale → instant** (`resolveWallTime(date, heure, fuseau)`, fonction du domaine, sans dépendance supplémentaire, fondée sur `Intl`). Elle renvoie l'un de trois résultats :
  - `ok` : un seul instant ;
  - `ambiguous` : deux instants. C'est le retour à l'heure d'hiver : à Paris, le 31/10/2027, 02:30 existe à 00:30Z puis à 01:30Z ;
  - `nonexistent` : aucun instant. C'est le passage à l'heure d'été : à Paris, le 28/03/2027, 02:30 n'existe pas. Une suggestion est fournie : 03:30.
- Le résultat ne dépend **pas** du fuseau du processus ou de l'appareil, seulement du fuseau IANA passé en paramètre. C'est vérifié en exécutant les contrôles sous 4 valeurs de `TZ`.

**Règles par usage :**

| Usage | Heure ambiguë | Heure inexistante |
|---|---|---|
| **Sommeil** (durée) | La saisie **demande une précision** : « 02:30 (première fois, heure d'été) » ou « 02:30 (seconde fois, heure d'hiver) ». La première est présélectionnée. L'enregistrement est impossible sans choix. | **Refus** avec correction proposée : « 02:30 n'existe pas cette nuit-là (passage à 03:00). Voulais-tu 03:30 ? » L'utilisateur accepte ou corrige. Rien n'est jamais décalé en silence. |
| **Événement / bloc horaire** (repère d'agenda) | Accepté sans question : on garde l'heure murale. Pour classer les éléments « À venir », c'est la **première** occurrence qui compte. | Accepté **avec avertissement** (« cette heure n'existe pas ce jour-là »), et affiché tel quel. Pour le classement, l'heure est décalée de l'ampleur du saut (02:30 → 03:30). |

**[v3] Validation des événements :**
- `allDay = true` : `start` et `end` sont absents. `endDate` est facultatif, mais s'il est présent, `endDate ≥ date` (événement de plusieurs jours).
- `allDay = false` : `start` est obligatoire, `end` facultatif.
  - Si `endDate` est absent ou égal à `date`, il faut `end > start`. Une durée nulle est refusée.
  - Si l'utilisateur saisit une fin plus tôt que le début, l'interface propose « se termine le lendemain ? » et remplit alors `endDate = date + 1`.
  - Si `endDate > date`, `end` peut prendre n'importe quelle valeur.
- La durée maximale d'un événement est de 31 jours.
- `timeZone` est obligatoire et doit être un identifiant IANA valide (vérifié avec `Intl`).

### 6.5 Voyage **[v3 — exemples et effet sur le bilan]**

- La date logique suit le **fuseau actuel de l'appareil**.
- Les données journalières sont des `LocalDate` : elles **ne bougent jamais** quand on change de fuseau. Rien n'est recalculé ni déplacé.
- **Exemples vérifiés (§11.2) :**
  - *Jour sauté* : départ de Los Angeles le 21/12 à 22:00, 13 h de vol, arrivée à Auckland le **23/12**. Le 22/12 n'a jamais été « aujourd'hui » sur l'appareil.
  - *Jour vécu deux fois* : départ d'Auckland le 23/12 à 19:00, 12 h de vol, arrivée à Los Angeles le **23/12** à 22:00 heure locale. Le 23/12 redevient « aujourd'hui ». L'app retrouve les habitudes **déjà cochées** du 23 : même clé `[habitId + date]`, aucune ligne en plus.
- **Effet dans l'app :**
  - Un jour sauté est un jour comme les autres, sans saisie. Habitudes, tâches et journal de ce jour restent consultables et modifiables à tout moment. S'il n'est pas complété, il compte comme non réussi pour les habitudes prévues ; on peut le marquer « off ».
  - Un jour vécu deux fois est **une seule** date : les saisies de la seconde « journée » complètent celles de la première.
  - Le **bilan hebdomadaire** porte sur les 7 `LocalDate` de la semaine, sans tenir compte des fuseaux : un jour sauté y figure (« sans saisie »), un jour vécu deux fois une seule fois.
- **Événements :** affichés à leur heure murale **d'origine**, avec le fuseau d'origine indiqué si l'appareil est ailleurs (« 14:00 · heure de Paris »). La conversion automatique est hors MVP.
- **Sommeil en voyage :** coucher et réveil sont saisis dans le **fuseau où ils ont eu lieu**. L'enregistrement n'a qu'un `timeZone`, celui choisi pour la saisie, qui est par défaut celui de l'appareil au réveil. Une nuit passée en avion est saisie en deux fois si nécessaire. Ce cas limite est accepté.

### 6.6 Tests

**Déjà exécutés : contrôles de règles (§11.2), sous `TZ` = Europe/Paris, America/New_York, Pacific/Auckland et UTC.**
- Date logique à 01:59, 02:00 et 04:00 avec `dayStartHour` 0, 2 et 4 ; 23:59 → 00:00 ; 01/01 → 31/12.
- `addDays` sur les changements d'heure 2027 et le 29/02/2028 ; début de semaine lundi ou dimanche.
- Heures ambiguës et inexistantes à Paris, New York et Auckland.
- Durées de sommeil (normale, heure d'été, heure d'hiver, coucher ambigu selon les deux choix, coucher inexistant refusé) ; recalcul après modification.
- Voyage : jour sauté et jour vécu deux fois.

**À écrire avec le code (non exécutés) : Vitest avec `TZ` ; Playwright avec `timezoneId` et `page.clock`.**
- App ouverte de 23:59:59 à 00:00:00 : l'accueil change, aucune donnée ne bouge.
- Retour de veille après minuit.
- Bilan sur la semaine 53 et le passage d'une année à l'autre.
- Changement de fuseau en cours de session : cocher à Paris, passer en New York puis en Tokyo, vérifier « aujourd'hui » et l'affichage des événements.
- Formulaires de saisie du sommeil (choix d'ambiguïté, correction proposée).

## 7. Périmètre du MVP **[v2 — Santé ajoutée ; v3 — DCG couvert]**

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
| **Études — DCG** | ✅ **[v3] dans le MVP, sans module dédié** | Priorité à court terme. Couvert par Domaine + Objectif + étapes d'examen + Tâches + Calendrier + Bilan (§7.3). |
| Projects | ⏳ Après MVP | Recouvre Objectifs + Tâches. **[v3] Ni table ni champ dans le MVP** (§4.5). |
| Insights | ⏳ Après MVP | Utile seulement avec des mois de données. Les statistiques du MVP vivent dans chaque module et dans le bilan. |
| Jardin | 🔶 Simple | Une plante par habitude, 5 stades selon le **total cumulé**. Elle ne régresse jamais. |
| Notifications | ❌ | Pas fiables sans serveur. |

### 7.1 Santé minimale — contenu exact

- **Poids :** une valeur par jour (kg, avec une décimale), une note facultative, l'historique en liste et une courbe SVG simple sur 30, 90 ou 365 jours. **Pas d'IMC, pas d'interprétation.**
- **Sommeil :** heures de coucher et de réveil, enregistrées comme instants (§6.4), avec durée calculée ; qualité de 1 à 5 facultative ; note. Affichage de la moyenne sur 7 jours **en heures**, sans jugement (pas de « mauvais sommeil »).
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
  - événements à venir ; **[v3] « Échéances »**, c'est-à-dire les étapes (dont les examens) dues dans les 30 prochains jours sur les objectifs actifs ; 3 objectifs actifs ; ruban de 7 jours ; journal du jour ; saisie santé rapide.
- **Habitudes :**
  - créer, modifier (avec historique des fréquences), archiver, supprimer, réordonner ;
  - fréquences quotidienne, jours précis, X par semaine, X par mois ;
  - cible oui/non ou quantité ; jour « off » ;
  - grille d'historique modifiable ;
  - série souple + régularité sur 30 jours + total cumulé ; plante.
- **Calendrier :** vues jour, semaine et mois ; événements ; tâches datées et blocs horaires ; filtre par domaine ; lien vers un objectif **ou une étape** ; échéances d'étapes affichées.
- **Objectifs :** horizon, échéance, motivation, statut ; étapes, **dont des étapes d'examen avec leurs tentatives [v3]** ; indicateur (§4.4) ; habitudes et tâches liées ; révisions ; clôture « atteint » ou « libéré ».
- **Journal :** entrées avec sauvegarde automatique ; questions guidées facultatives ; humeur facultative ; historique ; recherche plein texte ; liens vers des objectifs.
- **Bilan hebdo :**
  - 8 étapes ; les étapes 1 à 3 sont pré-remplies, avec un résumé santé facultatif et, **[v3]** pour chaque objectif actif, les étapes dues dans les 4 semaines et le nombre de tâches faites et restantes par étape ;
  - brouillon puis clôture avec instantané figé ;
  - historique ; priorités transformables en tâches ;
  - « Préparer pour Claude ».

### 7.3 Études — DCG dans le MVP **[v3 — nouveau]**

**Besoin.** Valider le diplôme :
- préparer les unités d'enseignement (UE) ;
- passer les épreuves, et repasser éventuellement certaines UE ;
- planifier les révisions ;
- voir les échéances au quotidien et dans le bilan.

**Hors besoin MVP :** une plateforme de cours, des fiches de cours, ou des calculs réglementaires (moyennes, compensations, notes éliminatoires).

**Les entités existantes suffisent-elles ?** Je les ai vérifiées une à une :

| Besoin | Entité existante | Suffisant ? |
|---|---|---|
| Espace « Études — DCG » | `Area` | ✅ |
| Objectif « Obtenir le DCG », progression | `Goal` en mode `milestones` | ✅ La progression vaut le % d'UE validées. |
| UE avec échéance d'examen | `Milestone.dueDate` | ✅ |
| Tâches de révision datées, blocs horaires | `Task.milestoneId`, `plannedDate`, `timeBlock` | ✅ |
| Séances planifiées, date d'épreuve dans le calendrier | `Event` | ⚠️ Il manque le lien vers l'UE : **`Event.milestoneId` ajouté**. |
| Régularité des révisions | `Habit` liée à l'objectif (ex. « Réviser 45 min », 5×/semaine) | ✅ |
| Échéances visibles dans Aujourd'hui et dans le bilan | Requêtes sur `Milestone.dueDate` | ✅ Fonction générique, utile à tout objectif. |
| **Statut d'une UE** (à préparer, présentée, validée, à repasser) **et résultats par session** | `Milestone` n'a que `doneAt` | ❌ **Insuffisant** |

**Plus petite extension retenue.**
- `Milestone.kind: 'step' | 'exam'`.
- Pour `exam`, une liste **incluse** `attempts: ExamAttempt[]` : session, date, résultat (`planned`, `passed`, `failed`, `absent`), note facultative sur un barème facultatif, commentaire.
- **Aucune nouvelle table** et aucune nouvelle référence, donc aucune règle de suppression supplémentaire.
- **Statut affiché, dérivé, jamais saisi deux fois :**
  - *validée* si `doneAt` est rempli ;
  - sinon *épreuve prévue* si la dernière tentative est `planned` ;
  - sinon *à repasser* si la dernière tentative est `failed` ou `absent` ;
  - sinon *à préparer*.
- Quand l'utilisateur enregistre une tentative `passed`, l'app **propose** de marquer l'UE comme validée. Elle ne le fait pas d'elle-même.
- *Alternatives écartées :*
  - une table `ExamAttempt` : plus de références et de règles de suppression, pour aucun gain dans le MVP ;
  - des UE comme objectifs séparés : on perd la vue d'ensemble « DCG » faute de hiérarchie d'objectifs.

**Exemple de configuration** (contenu fictif, saisi par l'utilisateur et non fourni par l'app) :
```
Area      « Études — DCG »
Goal      « Obtenir le DCG » · horizon long · mode milestones · targetDate = fin de session visée
 ├ Milestone kind=exam « UE n — intitulé » · dueDate = date d'épreuve
 │   attempts: [{ session:"Session A", outcome:"failed", score:8, scoreMax:20 },
 │              { session:"Session B", outcome:"planned", date: … }]   → statut « épreuve prévue »
 ├ Milestone kind=exam « UE m — intitulé » · doneAt = …                 → statut « validée »
 └ …
Task      « Réviser chapitre 3 » · milestoneId = UE n · plannedDate · timeBlock 18:00 + 60 min
Event     « Épreuve UE n » · milestoneId = UE n · date + heure
Habit     « Réviser » · 5×/semaine · goalId = DCG
```
L'app **ne contient aucune liste d'UE pré-remplie**. Les intitulés, dates et barèmes sont saisis par l'utilisateur, ce qui évite toute donnée fictive ou obsolète. Un modèle d'objectif « Préparer un diplôme » pourra venir après le MVP.

**Ce que l'utilisateur voit :**
- **Aujourd'hui :** les tâches de révision du jour et la section « Échéances » (« Épreuve UE n dans 12 jours »).
- **Objectif DCG :** la liste des UE avec leur statut dérivé, les tentatives, et les tâches faites et restantes par UE.
- **Bilan :** les UE dont l'épreuve tombe dans les 4 prochaines semaines, et les révisions faites ou restantes cette semaine.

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
| 1 | Perte de données (effacement par le navigateur, appareil perdu, désinstallation) | 🔴 | §5 : sauvegarde = fichier externe ; **[v3] fichier généré distingué de la sauvegarde confirmée** ; rappel fondé sur la sauvegarde confirmée ; sauvegarde automatique opportuniste ; fenêtre de perte affichée. |
| 2 | Pas de synchronisation | 🟠 | Un appareil principal. Modèle prêt (UUID, `updatedAt`, `deletionId`). |
| 3 | Dates : jour logique, changements d'heure, voyage | 🟠 | §6 + tests dans 4 fuseaux. |
| 4 | Migrations sur des années | 🟠 | §4.7 : fonctions pures, fixtures, instantané, refus des versions futures. |
| 5 | Import corrompu | 🟡 | §5.4–5.5. |
| 6 | Différences iOS non détectées par les tests automatisés | 🟠 | Contraintes intégrées + checklist sur iPhone réel. |
| 7 | Périmètre qui gonfle (Santé, DCG) | 🟠 | Santé limitée à §7.1. DCG traité par configuration + 1 extension d'étape (§7.3), sans module. Tout ajout passe par l'INBOX et une décision. |
| 8 | Look générique | 🟡 | Jetons propres, captures à chaque étape. |
| 9 | Performances après 5 ans | 🟢 | ~18 000 HabitLog + ~2 000 mesures : trivial avec des index. Journal chargé par pages. |
| 10 | Confidentialité : données locales **et** exports en clair | 🟡 | **[v3]** Local-first ≠ chiffré : quiconque accède au profil du navigateur ou à l'appareil déverrouillé peut lire les données. Avertissement dans Réglages et à l'export. Chiffrement optionnel après le MVP. |
| 11 | **[v3]** Règles de référence (rules.mjs) et code applicatif divergents | 🟡 | Les contrôles de règles deviennent des tests unitaires du domaine à l'étape 1-2 : mêmes cas, même résultat attendu. |

---

## 11. Plan de développement

### 11.1 Étapes

| Étape | Contenu | Résultat |
|---|---|---|
| **0. Conception** (v3) | Ce document + contrôles de règles | Revue ChatGPT de la v3 si souhaitée, puis **validation explicite de l'utilisateur** |
| **1. Fondations** | Projet Vite/TS, jetons et polices auto-hébergées, composants de base, navigation, Dexie + schémas + dépôts + intégrité + migrations, **sauvegardes complètes avec tests de corruption**, corbeille, réglages, PWA, test « aucune requête externe », CI. **[v3]** Reprise des contrôles de règles comme tests unitaires ; tests d'unicité sur IndexedDB réel (`fake-indexeddb`) ; test réel de la sauvegarde automatique dans Chrome. | Coquille installable et fiable |
| **2. Habitudes + Aujourd'hui** | Moteur de dates et de fréquences (tests multi-fuseaux), habitudes, accueil, tâches, ajout rapide, passage de minuit | Premier usage quotidien |
| **3. Calendrier + Objectifs** | Vues, événements, blocs horaires ; objectifs, étapes (dont étapes d'examen), indicateurs, révisions ; section « Échéances » | **[v3] Préparation du DCG utilisable** |
| **4. Santé + Journal** | §7.1 ; journal, recherche, questions guidées ; poids relié aux objectifs | — |
| **5. Bilan hebdo + IA copier-coller** | 8 étapes, instantanés, « Préparer pour Claude » | MVP complet |
| **6. Validation v1.0** | Accessibilité, responsive, hors ligne, import/export, performances, checklist iPhone, documentation | v1.0 |
| 7+. Après MVP | Projects, Insights, jardin complet, récurrence, import .ics, synchronisation, API IA optionnelle, chiffrement des exports | Selon l'usage réel |

Je recommande 2 à 3 semaines d'usage réel après l'étape 2.

### 11.2 Contrôles de règles déjà exécutés **[v3 — couverture précisée]**

**Ce que c'est.**
- `docs/verifications/rules.mjs` contient des **implémentations de référence** minimales, sans dépendance, des règles de ce document.
- `conception-checks.mjs` les vérifie sur des cas précis.
- `run-checks.sh` répète l'ensemble sous `TZ` = Europe/Paris, America/New_York, Pacific/Auckland et UTC, pour prouver que les règles ne dépendent pas du fuseau du processus.

**Ce que ce n'est pas.** Ce n'est **pas** le code de l'application, et ces contrôles ne testent **pas** l'application, qui n'existe pas.

**Résultat (21/12/2026, Node 22) : 82/82 dans chacun des 4 fuseaux.**

| Groupe | Nb | Contenu |
|---|---|---|
| objectifs | 8 | montée, descente, hors plage dans les deux sens, cible atteinte, aucune mesure → `null`, `baseline = target` refusé, cible modifiée |
| dates | 9 | 01:59, 02:00 et 04:00 avec `dayStartHour` 0, 2, 4 ; minuit ; 01/01 ; `addDays` aux changements d'heure ; 29/02 ; début de semaine |
| fuseaux | 6 | heures ambiguës et inexistantes à Paris, New York et Auckland ; aller-retour instant ↔ heure murale |
| sommeil | 9 | durées normale, heure d'été, heure d'hiver ; coucher ambigu (demande de choix, puis les 2 choix) ; inexistant refusé avec suggestion ; stockage en instants ; bornes ; recalcul |
| voyage | 3 | jour sauté, jour vécu deux fois, HabitLog non dupliqué |
| habitudes | 11 | tous les exemples du §4.8 (jours off, périodes incomplètes, changement de fréquence, quantité, jours non prévus, mensuel, archivage, série, meilleure série, total) |
| unicité | 7 | simulation d'un index unique qui inclut les lignes supprimées : bascule HabitLog, doublon refusé, remplacement, restaurer ou remplacer depuis la corbeille, purge, restauration par `deletionId` |
| sauvegarde | 8 | généré ≠ confirmé ; export non vérifié ; confirmation utilisateur ; autorisation refusée ou expirée ; écriture interrompue ; règles du rappel |
| contrastes | 21 | 17 paires de texte ≥ 4,5:1, 4 éléments d'interface ≥ 3:1 |

**Contrôle des contrôles.** 5 erreurs ont été introduites volontairement dans une copie de `rules.mjs` :
- arrondi au supérieur ;
- jour off non neutre ;
- ambiguïté ignorée ;
- export compté comme sauvegarde ;
- nouvelle ligne au lieu de réutilisation.

Chacune a fait échouer au moins un contrôle.

**Non couvert à ce stade, à faire avec le code :**
- schémas Zod et validation réelle ;
- **comportement réel de Dexie/IndexedDB** (l'unicité est seulement simulée) ;
- transactions et annulation ;
- migrations et fixtures ;
- export/import, sérialisation canonique et empreinte SHA-256 ;
- tests de corruption du §5.5 ;
- API File System Access réelle ;
- interface, accessibilité, hors ligne ;
- Safari/iPhone (WebKit absent de l'environnement) ;
- tests Playwright de changement de jour avec l'app ouverte.

---

## 12. Décisions de l'utilisateur **[validées le 01/01/2027]**

L'utilisateur a répondu « validé » aux propositions de la v3. Sont donc retenus :

1. **Vite + React Router** au lieu de Next.js ; pas de Recharts dans le MVP.
2. **Fusion Dashboard + Today** en une page d'accueil « Aujourd'hui ».
3. **Santé minimale dans le MVP** (§7.1) ; Projects et Insights après le MVP.
   - 3 bis. **DCG :** une UE = une étape d'examen avec ses tentatives (§7.3).
   - 3 ter. **Sauvegarde :** question « As-tu bien enregistré le fichier ? » après chaque export (§5.2).
   - 3 quater. **Série d'habitude** stricte mais secondaire, sans jokers dans le MVP (§4.8).
4. **Un appareil principal, sans synchronisation.** *Non précisé par l'utilisateur* (aucune proposition n'avait été faite). Par défaut : conception mobile d'abord, tests automatisés sur les formats téléphone et ordinateur. À confirmer quand cela changera une priorité.
5. **`dayStartHour` = 0** (minuit) par défaut, réglable de 0 à 6.
6. **Dépôt dédié :** toujours reporté. Le code vit dans `life-os/`, sur la branche de travail, sans toucher au site HUGINN.
7. **Tutoiement.**
8. **Palette et typographie** de l'aperçu (§9).

**Choix techniques faits en début d'étape 1** (détail dans `ARCHITECTURE.md`) :
- TypeScript **5.9**, et non 7.x : la version 7 est trop récente pour un socle qui doit durer.
- `@playwright/test` **1.63**, aligné sur le navigateur installé.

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
- **v3 (21/12/2026)** : traitement de la seconde revue ChatGPT.
  - A. Sommeil : `bedtimeAt`/`wakeAt` en instants UTC + `timeZone`, conversion explicite, règles pour heures ambiguës (choix demandé) et inexistantes (refus + suggestion), durée recalculée (§4.2, §6.4).
  - B. Sauvegarde : `lastExportGeneratedAt` distingué de `lastBackupConfirmedAt` ; confirmation utilisateur ; sauvegarde automatique opportuniste (jamais à la fermeture) ; fenêtre de perte ; états d'échec (§5.1, §5.2, §5.5).
  - C. DCG : intégré au MVP par configuration ; extension minimale `Milestone.kind` + `attempts` + `Event.milestoneId` ; section « Échéances » (§7.3).
  - D. `Task.projectId` et `Event.projectId` retirés du schéma MVP (§4.5).
  - E. Unicité et suppression douce précisées pour chaque entité à clé unique (§4.3).
  - F. Fréquences d'habitudes formalisées : périodes, segments, cibles au prorata, jours off, changement de version, régularité, série (§4.8).
  - Contrôles : `rules.mjs` + 82 contrôles × 4 fuseaux ; contrôle des contrôles par erreurs volontaires ; couverture et limites explicitées (§11.2).
  - Documentation : exemples de voyage et effet sur le bilan (§6.5) ; données locales non chiffrées (§5.1) ; validation des événements (§6.4).
- **Validation (01/01/2027)** : l'utilisateur valide la v3 (§12). Début de l'étape 1.
- **Étape 1 livrée (01/01/2027)**, version 0.1.0. Écarts par rapport au §11.1 :
  - CI reportée, car elle toucherait `.github/` du dépôt HUGINN ;
  - test réel de la sauvegarde automatique fait dans Chromium via OPFS (même API) ; le sélecteur de dossier et l'autorisation restent à tester à la main (`TESTS-IPHONE.md`, partie B) ;
  - axe SOFT disponible dans Fontsource : aucun sous-ensemblage manuel nécessaire (§9).
