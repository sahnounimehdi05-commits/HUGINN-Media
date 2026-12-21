# LIFE OS — Dossier de conception (Étape 1)

> Statut : proposition à valider. Aucune ligne de code applicatif n'a encore été écrite.
> Date : 21 décembre 2026.

---

## 0. Résumé en une page

| Question | Réponse courte |
|---|---|
| Est-ce faisable à 0 € ? | **Oui.** Tout tourne dans le navigateur, hébergement statique gratuit, aucune API payante. |
| Stack retenue | **Vite + React + TypeScript + Tailwind v4 + composants Radix/shadcn retravaillés + Dexie (IndexedDB) + Zod + date-fns + PWA.** Next.js et Recharts sont **écartés du MVP** (justification §2). |
| Le plus gros risque | **La perte de données.** Les navigateurs peuvent effacer le stockage local (Safari surtout). Sauvegarde, export et stockage « persistant » sont donc dans les fondations, pas en option. |
| La plus grosse limite | **Pas de synchronisation entre appareils dans le MVP.** Téléphone et ordinateur auront chacun leurs données. Le modèle de données est prévu pour la synchronisation, qui viendra plus tard (§6). |
| Ce que je déconseille | Fusionner **Dashboard** et **Today** (doublon). Repousser **Projects, Health, Insights** après le MVP. Pas de rappels/notifications dans le MVP (impossible de les rendre fiables sans serveur). Le jardin d'habitudes arrive en version simple d'abord. |
| Durée MVP estimée | 5 étapes de développement, chacune testée et livrable (§7). |

---

## 1. Diagnostic de faisabilité

### Environnement vérifié

- Node.js 22, npm 10, pnpm 10 : disponibles.
- Chromium + Playwright : disponibles (tests de bout en bout, tests responsive, hors ligne).
- Registre npm accessible : installation des dépendances possible.
- **Point d'attention :** le dépôt actuel (`HUGINN-Media`) est celui du site *HUGINN Daily Brief*. LIFE OS n'a rien à y faire à long terme. **Je recommande un dépôt dédié `life-os`** avant l'étape 2. Ce dossier `life-os/docs/` n'est qu'un emplacement provisoire, sur une branche de travail. Il n'affecte pas le site publié.

### Faisabilité par contrainte

| Contrainte | Faisable ? | Comment |
|---|---|---|
| 0 € | ✅ | Bibliothèques open source. Hébergement statique gratuit (GitHub Pages, Netlify ou Cloudflare Pages), ou usage purement local. |
| Local-first / hors ligne | ✅ | Base IndexedDB dans le navigateur + Service Worker (PWA) qui met l'application en cache. |
| Données à l'utilisateur | ✅ | Rien ne quitte l'appareil. Export JSON lisible à tout moment. |
| Responsive | ✅ | Conçu « mobile d'abord », avec une mise en page élargie sur ordinateur. |
| Évolutif sur des années | ✅ sous conditions | Schéma versionné, migrations testées, couche métier indépendante de l'interface. |
| IA plus tard, jamais indispensable | ✅ | Interface « fournisseur IA » abstraite. Dans le MVP : un bouton qui prépare un texte à coller dans Claude, sans aucune API (§8). |
| Synchronisation multi-appareils | ⚠️ **Pas dans le MVP** | Impossible sans un intermédiaire (serveur ou dossier cloud). Préparée dans le modèle de données. |
| Rappels / notifications | ⚠️ **Pas dans le MVP** | Une PWA sans serveur ne peut pas programmer de notifications de façon fiable, surtout sur iPhone. |

**Verdict : faisable**, à condition d'accepter deux limites honnêtes au départ : un seul appareil principal, et pas de rappels.

---

## 2. Stack technique définitive proposée

### Ce que je garde

| Choix | Rôle (en clair) | Pourquoi |
|---|---|---|
| **React 19 + TypeScript** | Construire l'interface. TypeScript vérifie la cohérence du code avant exécution. | Standard, très documenté, durable. TypeScript évite une grande partie des bugs de données. |
| **Tailwind CSS v4** | Styles. | Rapide, cohérent avec des « jetons » de design (couleurs, espacements). Rien de chargé en trop. |
| **shadcn/ui → mais retravaillé** | Composants de base (fenêtres, menus, sélecteurs). | shadcn n'est pas une dépendance : le code est copié dans le projet et nous le possédons. J'en garde la **mécanique accessible** (Radix : clavier, lecteurs d'écran). Je remplace **entièrement son apparence**, sinon on obtient le « look SaaS » que tu veux éviter. |
| **IndexedDB via Dexie.js** | La base de données du navigateur. | IndexedDB brut est pénible et piégeux. Dexie est mature (10+ ans), gère les **migrations de schéma** et offre des requêtes « vivantes » (l'écran se met à jour tout seul quand une donnée change). |
| **PWA** (via `vite-plugin-pwa`) | Installation sur téléphone/ordinateur + hors ligne. | Indispensable. Bonus important : sur iPhone, une app **installée sur l'écran d'accueil** est protégée contre l'effacement automatique du stockage de Safari. |

### Ce que je change

| Proposé | Remplacé par | Justification |
|---|---|---|
| **Next.js** | **Vite + React Router** | Next.js est conçu pour des sites avec serveur (rendu serveur, API, SEO). LIFE OS n'a **aucun serveur** et aucun besoin de référencement. Toutes les données vivent dans le navigateur, donc le rendu serveur n'apporte rien et complique tout : erreurs d'hydratation, accès à IndexedDB impossible côté serveur, intégration PWA moins directe. Vite produit un simple dossier de fichiers statiques, plus rapide à développer, plus simple à héberger et à maintenir. Si un jour un backend de synchronisation est nécessaire, ce sera un petit service séparé, pas une raison de choisir Next.js aujourd'hui. |
| **Recharts** | **Graphiques SVG maison** pour le MVP | Les visualisations du MVP sont petites et spécifiques : grille d'habitude façon calendrier, barres de la semaine, courbe de progression d'un objectif. Recharts pèse lourd (~100 Ko compressés) et son apparence par défaut fait « tableau de bord financier ». Des SVG sur mesure sont plus légers et plus beaux. On réévaluera Recharts quand le module **Insights** arrivera. |

### Ce que j'ajoute (le strict nécessaire)

| Ajout | Rôle |
|---|---|
| **Zod** | Valider toute donnée qui entre : formulaires, **import JSON**, migrations. Un seul schéma sert aux trois. |
| **date-fns** (+ locale `fr`) | Calculs de dates fiables (semaines commençant le lundi, changements d'heure). Léger, modulaire. |
| **lucide-react** | Icônes fines et cohérentes. Seules les icônes utilisées sont incluses. |
| **@fontsource** | Polices **hébergées avec l'app**, donc disponibles hors ligne, sans appel à Google. |
| **Vitest + fake-indexeddb** | Tests de la logique métier (séries, progression, import). |
| **Playwright** | Tests de bout en bout : parcours réels, mobile, hors ligne, changement de date. |

### Ce que je refuse explicitement

- **Redux, Zustand, etc.** : la base Dexie est la source de vérité, React gère l'état d'écran. Inutile d'ajouter une couche.
- **Éditeur riche (TipTap, Lexical) pour le journal** : lourd et complexe. Un champ texte soigné, avec sauvegarde automatique, suffit au MVP.
- **Bibliothèque de formulaires** (react-hook-form) : nos formulaires sont courts. À réévaluer si besoin.
- **Backend, comptes utilisateurs, authentification** : hors sujet pour un MVP local-first.

---

## 3. Architecture

### Vue d'ensemble

```
┌───────────────────────────── Navigateur ─────────────────────────────┐
│                                                                       │
│  Interface (pages & composants React)                                 │
│        │  lit via des « hooks » vivants        │ écrit via des actions │
│        ▼                                       ▼                      │
│  Couche données : dépôts (habitRepo, taskRepo…)                       │
│        │  valide (Zod), horodate, journalise les suppressions         │
│        ▼                                                              │
│  Dexie → IndexedDB  (base « lifeos »)   ·   base séparée « lifeos-demo »│
│                                                                       │
│  Logique métier pure (séries, progression, bilans) — sans React,      │
│  sans base : testable isolément                                       │
│                                                                       │
│  Service Worker (PWA) : met l'app en cache → fonctionne hors ligne    │
└───────────────────────────────────────────────────────────────────────┘
        ▲ export / import JSON (fichier que l'utilisateur garde)
```

**Principe clé :** la logique métier (calcul d'une série, d'un taux de régularité, d'un bilan) ne connaît ni l'interface ni la base. C'est ce qui permet de la tester sérieusement, et plus tard de la donner à une IA ou de la réutiliser dans une autre interface.

### Organisation des dossiers

```
life-os/
├─ src/
│  ├─ app/            # démarrage, routes, mise en page globale, navigation
│  ├─ ui/             # design system : Button, Input, Sheet, Dialog, Checkbox…
│  ├─ domain/         # logique pure + schémas Zod + types (aucun React)
│  │  ├─ schemas/     # un fichier par entité
│  │  ├─ habits/      # fréquences, séries, régularité, stade de la plante
│  │  ├─ dates/       # LocalDate, semaines, « aujourd'hui » logique
│  │  ├─ goals/       # calcul de progression
│  │  └─ review/      # construction des instantanés du bilan
│  ├─ data/           # Dexie : db.ts, migrations, dépôts, sauvegarde/import
│  ├─ features/       # un dossier par module
│  │  ├─ today/  habits/  calendar/  goals/  journal/  review/  settings/
│  ├─ ai/             # interface fournisseur + générateurs de contexte (vides au MVP)
│  └─ lib/            # petits utilitaires partagés
├─ tests/e2e/         # Playwright
├─ docs/              # ARCHITECTURE, DATA, ROADMAP…
└─ public/            # icônes PWA, manifest
```

Règle : **un composant = un fichier < ~200 lignes**. Au-delà, on découpe.

### Flux d'une action (exemple : cocher une habitude)

1. L'utilisateur coche « Marcher 30 min ».
2. Le composant appelle `habitLogRepo.toggle(habitId, '2026-12-21')`.
3. Le dépôt valide, écrit dans IndexedDB dans une transaction et met à jour `updatedAt`.
4. Toutes les vues qui lisent cette donnée (Aujourd'hui, page Habitudes, aperçu de la semaine) se mettent à jour **automatiquement**.
5. Aucune donnée n'est dupliquée, donc aucune désynchronisation possible entre écrans.

### Navigation

- **Ordinateur :** barre latérale fine à gauche, avec Aujourd'hui · Calendrier · Habitudes · Objectifs · Journal · Bilan, puis Réglages en bas.
- **Mobile :** barre en bas avec 5 entrées : Aujourd'hui · Calendrier · Habitudes · Journal · Plus.
- **Bouton « + » global (ajout rapide)** sur chaque écran : tâche, événement, entrée de journal. C'est la fonction la plus importante pour un usage quotidien réel : capturer une idée en 3 secondes.
- Raccourcis clavier sur ordinateur (`N` nouvelle tâche, `J` journal, `T` aujourd'hui).

---

## 4. Modèle de données

### Conventions communes (valables pour toutes les entités)

| Champ | Type | Pourquoi |
|---|---|---|
| `id` | UUID (texte) | Identifiant stable, généré sur l'appareil, jamais réutilisé. Indispensable pour un import sans collision et une future synchronisation. |
| `createdAt`, `updatedAt` | Horodatage ISO UTC | Savoir quoi est plus récent (sync future, résolution de conflits). |
| `deletedAt` | Horodatage ou `null` | **Suppression douce** : l'élément part dans une **Corbeille** consultable. Purge définitive manuelle, après confirmation. |

**Gestion des dates (point critique) :**
- Ce qui appartient à **un jour** (habitude cochée, entrée de journal, tâche planifiée) est stocké en **`LocalDate` = `"2026-12-21"`**. Pas d'heure, pas de fuseau. Cocher une habitude à 23h50 ne la fera jamais glisser au lendemain à cause d'un fuseau.
- Ce qui a **une heure** (événement) : `date` + `"HH:mm"` en heure locale « murale ». C'est le comportement attendu d'un agenda personnel. Le fuseau de création est mémorisé pour les rares cas de voyage.
- Les horodatages techniques sont en UTC.
- La semaine commence le **lundi** (réglable).
- Option **« début de journée logique »** (ex. 4h du matin) : un couche-tard qui coche à 1h compte encore pour la veille. Option peu coûteuse, très appréciée dans les applications d'habitudes.

### Entités

```ts
// ── Transversal ───────────────────────────────────────────
Area          // « Domaine de vie » : Santé, Travail, Relations, Soi…
  name, colorToken, icon, order, archivedAt?
  // Remplace des « catégories » propres à chaque module : un seul système partagé.

// ── Habitudes ─────────────────────────────────────────────
Habit
  title, description?, areaId?, goalId?, icon, colorToken, order
  target:   { kind: 'check' }
          | { kind: 'quantity', amount: number, unit: string }   // ex. 8 verres, 20 pages
  schedule: ScheduleVersion[]     // historique des fréquences (voir ci-dessous)
  startDate: LocalDate
  archivedAt?                     // archiver ≠ supprimer : l'historique reste visible

ScheduleVersion
  from: LocalDate
  frequency: { type: 'daily' }
           | { type: 'weekdays', days: (1..7)[] }   // ex. lun-mer-ven
           | { type: 'perWeek',  count: number }    // ex. 3 fois / semaine, jours libres
           | { type: 'perMonth', count: number }

HabitLog                          // une ligne par habitude et par jour, au plus
  habitId, date: LocalDate, value: number, status: 'done' | 'skipped', note?
  // index unique [habitId + date]
```

> **Pourquoi un historique de fréquences ?** Si tu passes de « tous les jours » à « 3 fois par semaine » en mars, tes statistiques de janvier doivent rester calculées avec l'ancienne règle. Sans cela, l'application réécrit le passé.
>
> **Pourquoi `skipped` ?** C'est un « jour off » assumé (maladie, voyage). Il ne compte ni comme réussi ni comme manqué. C'est l'application concrète de « une journée manquée ne détruit rien ».

```ts
// ── Tâches & événements ───────────────────────────────────
Task
  title, notes?, status: 'todo' | 'done' | 'cancelled'
  priority: 'high' | 'normal' | 'low'
  plannedDate?: LocalDate          // « je la fais tel jour »
  dueDate?: LocalDate              // « elle doit être faite avant »
  timeBlock?: { start: 'HH:mm', durationMin: number }   // organisation temporelle
  areaId?, goalId?, projectId?, milestoneId?
  completedAt?, order
  checklist?: { id, text, done }[] // sous-étapes simples, sans sous-tâches imbriquées

Event
  title, notes?, location?
  date: LocalDate, allDay: boolean, start?: 'HH:mm', end?: 'HH:mm', endDate?: LocalDate
  timeZone: string
  areaId?, goalId?, projectId?
  recurrence?: null                // réservé : récurrence prévue après le MVP

// ── Objectifs ─────────────────────────────────────────────
Goal
  title, why?                      // la motivation, utile au bilan et à l'IA
  horizon: 'short' | 'medium' | 'long'      // ≈ <3 mois · 3–12 mois · >1 an (indicatif)
  status: 'active' | 'paused' | 'achieved' | 'released'   // « libéré », pas « échoué »
  areaId?, startDate, targetDate?
  progressMode: 'milestones' | 'metric' | 'manual'
  metric?: { unit, startValue, targetValue }   // ex. 0 → 10 km ; 82 → 76 kg
  closedAt?, closingNote?

Milestone       goalId, title, dueDate?, doneAt?, order
GoalCheckin     goalId, date: LocalDate, value?: number, note?   // historique de mesure

// ── Journal ───────────────────────────────────────────────
JournalEntry
  date: LocalDate, title?, body: string
  prompts?: { question: string, answer: string }[]  // la question est copiée, pas référencée :
                                                     // modifier un modèle ne réécrit pas le passé
  mood?: 1..5                      // facultatif, jamais transformé en « score de vie »
  tags: string[], goalIds: string[]

// ── Bilan hebdomadaire ────────────────────────────────────
WeeklyReview
  weekStart: LocalDate (lundi, unique), status: 'draft' | 'done'
  snapshot: { habits: [...taux par habitude], tasks: {done, open, carried},
              goals: [...progression], events: n }  // figé à la clôture
  wins, challenges, lessons, adjustments: string
  nextPriorities: { text, taskId? }[]   // peut créer de vraies tâches pour la semaine suivante
  completedAt?

// ── Après MVP (schéma défini dès maintenant, écrans plus tard) ─
Project         title, description, status: 'idea'|'active'|'paused'|'done', priority,
                startDate?, dueDate?, areaId?, goalId?, notes   // progression = tâches liées
ActivitySession date, type, durationMin, distanceKm?, effort?: 1..5, notes?
Measurement     date, kind: 'weight'|'sleepHours'|'sleepQuality'|..., value, unit, note?
MealNote        date, moment, text                              // notes libres, pas de calories

// ── Système ───────────────────────────────────────────────
Settings (singleton)   displayName?, weekStartsOn, dayStartHour, theme, lastBackupAt…
Meta (singleton)       schemaVersion, deviceId, createdAt
```

### Relations

```
Area 1──* Habit, Task, Event, Goal, Project
Goal 1──* Milestone, GoalCheckin ; Goal 1──* Habit/Task/Event/Project (lien facultatif)
Habit 1──* HabitLog
Project 1──* Task
JournalEntry *──* Goal (via goalIds)
WeeklyReview → instantané figé + tâches créées
```

Les liens sont **tous facultatifs**. Rien n'oblige à rattacher une tâche à un objectif : la structure aide, elle ne contraint pas.

### Suppressions

| Action | Effet |
|---|---|
| Supprimer une tâche, un événement ou une entrée | → Corbeille (restaurable). |
| Supprimer une habitude | Confirmation explicite. L'**archivage** est proposé en premier. Si suppression : habitude **et** ses réalisations vont ensemble en corbeille. |
| Supprimer un objectif | Les tâches et habitudes liées **ne sont pas supprimées**. Leur lien est simplement retiré, et la boîte de confirmation l'annonce. |
| Vider la corbeille | Double confirmation. C'est la seule suppression définitive. |

### Export, import, sauvegarde

- **Format d'export** (un seul fichier JSON lisible) :
  ```json
  { "format": "life-os-export", "schemaVersion": 1, "exportedAt": "…",
    "data": { "areas": [], "habits": [], "habitLogs": [], "tasks": [], … } }
  ```
- **Import :**
  1. Lecture du fichier.
  2. Contrôle du format et de la version, avec **migration** si le fichier vient d'une ancienne version.
  3. **Validation Zod de chaque enregistrement** et des liens (aucune référence orpheline).
  4. **Aperçu** : « 12 habitudes, 3 450 réalisations, 210 tâches… ».
  5. **Sauvegarde automatique de l'état actuel**.
  6. Remplacement dans **une seule transaction** : tout ou rien, jamais de base à moitié importée.

  La fusion de deux bases est volontairement **hors MVP**, car complexe et source d'erreurs.
- **Rappel de sauvegarde** doux si la dernière date de plus de 7 jours.
- Sur Chrome/Edge ordinateur : option **sauvegarde automatique dans un dossier choisi** (API File System Access), par exemple un dossier Drive ou iCloud synchronisé. Gratuit, et utile en attendant une vraie synchronisation.
- **Données de démonstration :** dans une **base séparée** (`lifeos-demo`), activée par un mode « Découvrir avec des exemples » clairement signalé à l'écran. Elles ne se mélangent **jamais** aux vraies données.

---

## 5. Périmètre précis du MVP

### Avis critique sur les modules demandés

| Module | Verdict | Raison |
|---|---|---|
| **Dashboard + Today** | 🔶 **À fusionner** | Les deux affichent la même chose : habitudes du jour, tâches, événements. Deux pages presque identiques, c'est de la navigation inutile chaque matin. **Proposition :** une page d'accueil **« Aujourd'hui »** qui *est* le tableau de bord (salutation, journée, habitudes, priorités, prochains événements, objectifs actifs, mini-aperçu de la semaine). L'« organisation temporelle » (blocs horaires) vit dans la **vue Jour du calendrier**. |
| Habits | ✅ MVP | Cœur de l'usage quotidien. |
| Calendar | ✅ MVP, réduit | Jour/semaine/mois, événements et tâches datées. **Sans** récurrence d'événements, glisser-déposer ni synchro Google (qui demanderait OAuth et un serveur). L'import `.ics` vient après le MVP. |
| Goals | ✅ MVP | Avec étapes et indicateur mesurable. Pas de hiérarchie d'objectifs : un seul niveau, des étapes en dessous. Les systèmes OKR à plusieurs étages sont abandonnés au bout de deux semaines. |
| Journal | ✅ MVP | Simple, rapide, fiable. |
| Weekly Reset | ✅ MVP | C'est ce qui donne du sens au reste, et c'est le meilleur point d'entrée pour l'IA. |
| Projects | ⏳ Après MVP | Recouvre largement Objectifs + Tâches. Le schéma est prêt (`Task.projectId`). On verra à l'usage si c'est vraiment nécessaire. |
| Health | ⏳ Après MVP | Utile, mais l'alimentation est un gouffre (bases nutritionnelles, calories). Je proposerai des **notes libres**, pas un compteur de calories. En attendant, beaucoup de choses se suivent déjà comme habitudes quantifiées (pas, eau, sommeil). |
| Insights | ⏳ Après MVP | Les statistiques utiles du MVP sont déjà sur la page de chaque habitude et objectif, et dans le bilan. Un module dédié n'a de sens qu'avec des mois de données. |
| Jardin d'habitudes | 🔶 Version simple au MVP | Une **plante par habitude** qui grandit selon le **total cumulé** des réalisations, pas selon la série. Elle ne meurt jamais et ne régresse pas ; une période creuse la rend seulement « au repos ». Le jardin complet, avec composition et saisons, viendra ensuite. |
| Rappels / notifications | ❌ Hors MVP | Pas fiables sans serveur. Je préfère ne rien promettre que livrer quelque chose qui ne marche qu'une fois sur deux. |

### Contenu exact du MVP (v1.0)

**Fondations**
- PWA installable, fonctionne hors ligne, thème clair et thème sombre « soirée ».
- Base locale avec migrations ; stockage persistant demandé au navigateur.
- Export JSON, import validé, rappel de sauvegarde, corbeille.
- Domaines de vie (catégories partagées) ; réglages.
- Ajout rapide global.

**Aujourd'hui (accueil)**
- Salutation et date ; progression du jour exprimée **en mots et en anneau doux** (« 4 habitudes sur 6, 2 priorités faites »), jamais en note sur 100.
- Habitudes du jour, cochables, avec saisie de quantité.
- Tâches : priorités en tête, puis le reste ; ajout, statut, report au lendemain en un geste.
- Prochains événements ; objectifs actifs (3 max affichés) ; ruban des 7 jours ; accès au journal du jour.
- Gestion du **passage de minuit** : si l'app reste ouverte, « aujourd'hui » se met à jour. Les tâches non faites d'hier sont proposées, jamais déplacées en silence.

**Habitudes**
- Créer, modifier, archiver, supprimer, réordonner.
- Fréquences : quotidienne, jours précis, X fois par semaine, X fois par mois. Cible oui/non ou quantité.
- Historique : grille calendrier, modifiable rétroactivement.
- Série **souple** : elle tolère les jours non prévus et les jours « off ». En parallèle, le **taux de régularité sur 30 jours** et le **total cumulé**, qui ne redescend jamais.
- Plante simple (5 stades).

**Calendrier**
- Vues jour, semaine, mois.
- Événements (créer, modifier, supprimer) et tâches datées ou en blocs horaires.
- Filtre par domaine ; lien vers un objectif.

**Objectifs**
- Horizon, échéance, motivation, statut.
- Étapes ; indicateur mesurable avec historique des relevés ; progression calculée.
- Habitudes et tâches liées visibles sur la page de l'objectif.
- Clôture avec note (« atteint » ou « libéré »).

**Journal**
- Une entrée par jour (ou plus), sauvegarde automatique.
- Questions guidées facultatives, modifiables.
- Humeur facultative.
- Historique chronologique ; **recherche plein texte** ; lien facultatif à des objectifs.

**Bilan hebdomadaire**
- Parcours guidé en 8 étapes, celles de ta demande.
- Les étapes 1 à 3 sont **pré-remplies automatiquement** à partir des données (habitudes, objectifs, tâches).
- Brouillon sauvegardé, clôture qui **fige un instantané**, historique consultable.
- Les priorités de la semaine suivante peuvent devenir de vraies tâches.
- Bouton **« Préparer pour Claude »** (§8).

---

## 6. Principaux risques techniques

| # | Risque | Gravité | Parade |
|---|---|---|---|
| 1 | **Effacement des données par le navigateur.** Safari efface le stockage d'un site non installé après 7 jours sans visite ; tout navigateur peut vider le stockage s'il manque d'espace ; un « effacer les données de navigation » suffit. | 🔴 Élevée | Demande de stockage persistant (`navigator.storage.persist`). **Installation PWA recommandée** et expliquée dès le premier lancement. Rappels d'export. Sauvegarde automatique vers un dossier (Chromium). Indicateur « dernière sauvegarde » visible dans Réglages. |
| 2 | **Pas de synchro** téléphone ↔ ordinateur | 🟠 Moyenne (usage) | Choisir un appareil principal pour le MVP. Modèle prêt (UUID, `updatedAt`, suppressions douces). Options futures, à décider plus tard : fichier de synchro dans ton cloud, ou petit service de synchro auto-hébergé ou en offre gratuite. |
| 3 | **Dates et fuseaux** : minuit, changement d'heure, semaines ISO, « jour logique » | 🟠 Moyenne | `LocalDate` pour tout ce qui est journalier ; un seul module `dates/` testé avec des cas limites (dernier dimanche de mars et d'octobre, 31 décembre, 23h59). Tests Playwright avec horloge simulée. |
| 4 | **Migrations de schéma** sur plusieurs années | 🟠 Moyenne | Versions numérotées ; chaque migration testée sur un jeu de données de la version précédente ; sauvegarde automatique avant migration. |
| 5 | **Explosion du périmètre** (10 modules) | 🟠 Moyenne | MVP limité à 6 écrans. Chaque module suivant doit d'abord prouver son utilité à l'usage. |
| 6 | **Limites iOS** (PWA moins bien traitée, pas de tâche de fond) | 🟡 Faible à moyenne | Tests réguliers sur Safari iOS. Fonctionnalités conçues sans dépendre du fond. |
| 7 | **Import corrompu ou d'une autre version** | 🟡 Faible | Validation complète, aperçu, transaction tout-ou-rien, sauvegarde préalable. |
| 8 | **Look « générique »** malgré les intentions | 🟡 Faible | Jetons de design propres, composants réécrits, revue visuelle avec captures à chaque étape. |
| 9 | **Performances après des années** | 🟢 Faible | Ordre de grandeur : 10 habitudes × 365 j × 5 ans ≈ 18 000 lignes, ce qui est trivial pour IndexedDB avec des index. Les listes longues (journal) sont chargées par pages. |

---

## 7. Plan de développement par étapes

Chaque étape se termine par : tests verts, vérification manuelle (captures ordinateur et mobile), documentation à jour et **démonstration avant de passer à la suivante**.

| Étape | Contenu | Résultat livrable |
|---|---|---|
| **0. Conception** (ce document) | Analyse, stack, modèle, design | Ta validation |
| **1. Fondations** | Dépôt dédié, Vite/TS/Tailwind, jetons de design + polices, composants de base, navigation responsive, Dexie + schémas Zod + dépôts + migrations, réglages, domaines, corbeille, **export/import/sauvegarde**, PWA hors ligne, CI de tests | Coquille installable, vide mais fiable : on peut déjà exporter et importer |
| **2. Habitudes + Aujourd'hui** | Moteur de fréquences et de séries (très testé), écrans Habitudes, page Aujourd'hui avec habitudes et tâches, ajout rapide, passage de minuit | **Premier usage quotidien réel possible** |
| **3. Calendrier + Objectifs** | Vues jour/semaine/mois, événements, blocs horaires ; objectifs, étapes, indicateurs, liens | Organisation et cap |
| **4. Journal + Bilan hebdo** | Journal, recherche, questions guidées ; parcours du bilan en 8 étapes, instantanés, « Préparer pour Claude » | **MVP fonctionnel complet** |
| **5. Validation & publication v1.0** | Passe complète : accessibilité (clavier, contraste, lecteur d'écran), responsive, hors ligne, import/export, performances, iOS ; README, ARCHITECTURE, DATA, ROADMAP, CHANGELOG ; mise en ligne statique gratuite | **v1.0** |
| 6+. Après MVP, selon l'usage réel | Jardin complet · Projects · Health · Insights · récurrence d'événements · import .ics · synchronisation · IA connectée en option (clé API personnelle) | — |

Je recommande de **vivre 2 à 3 semaines avec l'étape 2** avant d'aller loin dans l'étape 3 : l'usage réel corrigera la conception mieux que n'importe quel document.

---

## 8. Préparation de l'IA (Claude)

- **Dans le MVP, sans aucune API :** dans le bilan hebdo, un bouton **« Préparer pour Claude »** génère un texte structuré : résumé de la semaine, habitudes difficiles, objectifs, tes réponses, et une demande précise (« aide-moi à ajuster… »). Il est copié dans le presse-papier, et tu le colles dans claude.ai avec ton compte habituel. Coût : 0 €. Utilité : immédiate. Tu vois exactement ce qui est partagé.
- **Architecture :** un dossier `ai/` avec :
  - des **générateurs de contexte** (fonctions pures : données → texte résumé, sans données superflues) ;
  - une interface `AIProvider { analyze(context, task) }` dont la seule implémentation MVP est « copier-coller ».
- **Plus tard :** une implémentation « API Claude avec ta propre clé », facultative, désactivée par défaut et clairement signalée. Toutes les fonctions restent utilisables sans elle.

---

## 9. Design system

> Je n'ai pas pu consulter softhourplanner.app : le site est inaccessible depuis mon environnement. Cette proposition repose sur ta description (crème, sauge, beige, blanc cassé, brun doux ; minimalisme doux et naturel). Un aperçu visuel est fourni dans `design-preview.html`.

### Intention

**« Un carnet en papier, posé sur une table en bois, près d'une plante. »**
Calme, chaleureux, lisible. L'interface s'efface derrière ta journée.

### Couleurs (thème clair « Jour »)

| Jeton | Hex | Usage | Contraste vérifié |
|---|---|---|---|
| `bg` crème | `#F6F1E7` | Fond de l'application | — |
| `surface` blanc cassé | `#FCFAF5` | Zones de saisie, feuilles, fenêtres | — |
| `sunken` beige | `#EEE7DA` | Zones en retrait, survol, cases vides | — |
| `line` beige foncé | `#E2D8C6` | Filets de séparation, bordures | — |
| `ink` brun encre | `#3B3129` | Texte principal | 11,3:1 ✅ |
| `ink-soft` brun doux | `#75685A` | Texte secondaire, métadonnées | 4,8:1 ✅ AA |
| `sage` vert sauge foncé | `#5A6E50` | Accent : actions, coches, liens, focus | 4,9:1 ✅ AA |
| `sage-mid` | `#8A9B7E` | Décor uniquement (plantes, barres) | jamais pour du texte |
| `sage-soft` | `#DDE4D5` | Fonds d'éléments accomplis, sélection | — |
| `clay` terre cuite | `#9A5240` | Suppression, erreurs (rare) | 5,1:1 ✅ |
| `honey` miel | `#86693F` | Priorité haute, attention | 4,5:1 ✅ |

**Thème sombre « Soirée »** (chaud, jamais noir pur) : fond `#23211D`, surface `#2B2924`, texte `#ECE5D8` (12,8:1), texte doux `#ADA393` (6,5:1), sauge `#A3B596` (7,4:1).

**Domaines de vie :** 8 teintes douces et désaturées (sauge, olive, sable, argile, lavande grisée, bleu brume, rose poudré, ocre), toujours accompagnées d'une icône ou d'un nom. La couleur n'est jamais le seul indicateur.

### Typographie

- **Titres : Fraunces**, une serif douce à axes variables (« SOFT », « WONK »). Elle donne l'élégance éditoriale et la chaleur, à l'opposé du look SaaS.
- **Texte et interface : Figtree**, une sans-serif ronde, très lisible en petit, plus chaleureuse qu'Inter.
- **Journal :** le corps de texte des entrées est en Fraunces, en taille confortable, pour la sensation d'écrire dans un carnet.
- Échelle : 13 · 15 · 17 (base mobile) · 20 · 24 · 32 · 40. Interlignage de 1,55 pour le texte et de 1,15 pour les titres.
- Chiffres tabulaires pour les heures et les compteurs.
- Polices **auto-hébergées** : rien n'est chargé depuis Internet.

### Espace, formes, profondeur

- Grille de 4 px. Les espacements courants sont 8, 12, 16, 24, 32, 48 et 64. **On ose le vide** : les sections sont séparées par l'espace et des filets fins, **pas par des cartes**.
- Coins arrondis : 8 px (champs, puces), 14 px (blocs), 22 px (feuilles, fenêtres), cercle (cases d'habitude, avatars).
- Ombres quasi absentes. Une seule ombre très diffuse et chaude, réservée à ce qui **flotte** (fenêtres, menus, bouton +).
- Largeur de lecture maximale ~ 680 px pour le journal. Sur ordinateur, la page Aujourd'hui s'organise en deux colonnes asymétriques.

### Composants clés (comportement et apparence)

- **Case d'habitude :** un cercle qui se remplit de sauge avec une petite pousse ✓ (180 ms). Pour une quantité, l'anneau se remplit progressivement.
- **Ligne de tâche :** case carrée arrondie, titre, et en discret : heure, domaine, objectif. Glisser vers la gauche pour reporter (mobile), menu sur ordinateur.
- **Anneau du jour :** un seul anneau fin, sans pourcentage géant, accompagné d'une phrase.
- **Feuille (sheet) :** sur mobile, création et édition dans un panneau qui monte du bas. Sur ordinateur, panneau latéral. On ne quitte jamais le contexte.
- **Boutons :** principal (fond sauge, texte crème), secondaire (filet + texte encre), discret (texte seul). Pas plus d'un bouton principal par écran.
- **États vides :** une phrase utile et une action, accompagnées d'une petite illustration au trait. Jamais de fausses données.

### Mouvement

- Durées de 120 à 240 ms, courbe d'accélération douce et sortante.
- Animations réservées au **retour d'action** (cocher, ajouter, terminer) et aux transitions de feuilles.
- Aucune animation en boucle.
- `prefers-reduced-motion` respecté : les animations deviennent de simples fondus.

### Ton des textes

- Doux, direct, jamais culpabilisant. Exemples : « Pas encore » plutôt que « Échec » ; « Journée au repos » ; « Ce n'est qu'une journée, la suite t'attend ».
- **Aucun score de valeur personnelle.** Les chiffres décrivent des actions (« 18 séances ce mois-ci »), jamais la personne.
- Tutoiement ou vouvoiement : **à choisir** (je propose le tutoiement, plus intime pour un outil personnel).

### Accessibilité

Contraste AA vérifié sur toutes les paires texte/fond ci-dessus, navigation complète au clavier, focus visible (anneau sauge de 2 px), cibles tactiles ≥ 44 px, étiquettes pour lecteurs d'écran, composants Radix pour les fenêtres et menus.

---

## 10. Décisions que je te demande de valider

1. **Vite à la place de Next.js**, et pas de Recharts au MVP.
2. **Fusion Dashboard + Today** en une page d'accueil « Aujourd'hui ».
3. **Projects, Health et Insights après le MVP** ; jardin d'habitudes en version simple.
4. **Un appareil principal** au MVP (pas de synchro), avec sauvegardes fortes.
5. **Dépôt GitHub dédié `life-os`**, plutôt que l'intérieur de HUGINN-Media.
6. Tutoiement ou vouvoiement dans l'interface.
7. Palette et typographie de l'aperçu (`design-preview.html`) : à ajuster selon ton ressenti.
