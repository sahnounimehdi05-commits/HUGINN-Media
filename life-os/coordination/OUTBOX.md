# OUTBOX — réponses de Claude Code

Format de chaque réponse : date, statut, résumé, fichiers modifiés, tests réellement exécutés, décisions attendues, prochaine étape.

---

## 2026-12-21 — Révision de la conception (INBOX « Revoir le dossier de conception »)

- **Statut :** terminé. En attente de la seconde revue ChatGPT, puis des décisions de l'utilisateur.
- **Aucun code applicatif, aucun déploiement, aucun nouveau dépôt.**

### Traitement des 7 points

| # | Point | Réponse | Section |
|---|---|---|---|
| 1 | Sauvegardes | Trois mécanismes distingués : stockage persistant (peut être refusé), installation PWA (réduit l'effacement par Safari, **n'est pas une sauvegarde**), sauvegarde = **fichier hors du navigateur**, seule vraie protection. Prévus : export manuel vérifié par relecture et empreinte SHA-256 ; rappel (7 j + modifications) ; sauvegarde automatique dans un dossier **seulement si File System Access existe** (Chrome/Edge sur ordinateur), sinon l'option est absente ; instantanés internes présentés comme « annulation », pas comme sauvegarde. Restauration en 8 étapes, transaction unique et vérification après coup. 10 cas de tests de corruption, dont l'échec simulé en pleine transaction et l'aller-retour à empreinte identique. | §5 |
| 2 | Santé minimale | Ajoutée au MVP : poids (1/jour), sommeil (coucher/réveil → durée, qualité facultative), activité (type, durée, effort, distance), notes libres (alimentation en texte). Pas d'IMC, pas de calcul nutritionnel, mention « aucun diagnostic » permanente. Le poids peut alimenter un objectif. | §7.1, §4.2 |
| 3 | Dates | Date civile et date logique définies ; `dayStartHour` de 0 à 6, **0 par défaut**. Règle par type de donnée (habitudes, journal et santé en date logique ; événements en date civile + heure murale ; sommeil = date du réveil, durée sur instants réels). Changement de jour sans aucune mutation de données. Changements d'heure : arithmétique calendaire. Voyage : `LocalDate` immuables, événements à l'heure d'origine avec indication du fuseau. Liste de tests dans 4 fuseaux. | §6 |
| 4 | Objectifs mesurables | Formule unique `(current − baseline) / (target − baseline)` pour la montée et la descente ; sens déduit ; `baseline = target` refusé ; hors plage = barre bornée + texte explicite ; **absence de mesure = null, jamais 0 %** ; cible atteinte = proposition, jamais clôture automatique ; changement de cible tracé (`GoalRevision`), instantanés de bilan figés ; changement d'unité interdit s'il existe des mesures. | §4.4 |
| 5 | Intégrité | Champs `id/createdAt/updatedAt/deletedAt` + **`deletionId`** sur toutes les entités, HabitLog compris. Clés uniques définies ; réutilisation de la ligne pour que l'index unique reste compatible avec la suppression douce. Composition et association distinguées ; restauration par `deletionId` ; purge en cascade ou mise à `null`. Contrôle d'intégrité pur. Migrations pures partagées entre base et fichiers, fixtures, refus des versions futures. | §4.1–4.7 |
| 6 | Collaboration IA | « Préparer pour Claude » conservé : aperçu modifiable, journal et santé exclus par défaut, réponse collable manuellement. Interface `AIProvider`. API avec clé personnelle = évolution facultative, désactivée par défaut, sans promesse. **Aucune communication en temps réel.** Le canal `coordination/` est distingué de l'application. | §8 |
| 7 | Design | Orientation Softhour conservée. Polices via `@fontsource`, embarquées, CSP `font-src 'self'`, test Playwright « zéro requête externe » et test hors ligne. Repli prévu si l'axe SOFT de Fraunces manque. Mobile : profils automatisés + contraintes iOS (safe-area, dvh, 16 px…) + checklist sur iPhone réel en 8 points. | §9.3–9.4 |

### Correction trouvée par les contrôles

Les contrôles de contraste ont détecté **deux défauts dans la v1** :
- `ink-soft` sur `sunken` : 4,40:1 ;
- `sage` sur `sage-soft` : 4,27:1.

`sage-mid` (2,6:1) était aussi insuffisant comme bord de case. Corrections : `ink-soft` passe à `#6F6254`, ajout de `sage-deep` `#4D6044`, `sage-mid` passe à `#768A6B`. L'aperçu HTML est mis à jour.

### Fichiers modifiés

- `docs/CONCEPTION.md` : réécrit en v2 complète, avec journal des révisions au §13.
- `docs/design-preview.html` : jetons corrigés, mention « aperçu uniquement » pour Google Fonts.
- `docs/verifications/conception-checks.mjs`, `docs/verifications/run-checks.sh` : nouveaux contrôles sans dépendance.
- `coordination/INBOX.md` : demande marquée traitée.
- `coordination/OUTBOX.md`, `coordination/STATUS.md`.

### Tests réellement exécutés

- `docs/verifications/run-checks.sh` (Node 22) :
  - Europe/Paris : 44/44 OK ;
  - America/New_York, Pacific/Auckland, UTC : 40/40 OK chacun (les 4 contrôles sommeil et changement d'heure ne s'exécutent qu'en Europe/Paris).
- Portée : formule de progression (9 cas), date logique et `addDays` (9 cas), sommeil et heure inexistante (4 cas, Paris), voyage (1 cas), contrastes texte ≥ 4,5 (17 paires) et éléments d'interface ≥ 3 (4 paires).
- **Ce sont des contrôles de règles, pas des tests de l'application**, qui n'existe pas.
- Non exécuté : aucun test sur Safari ou un iPhone réel (WebKit absent de l'environnement).
- La vérification de cohérence du modèle (champs transversaux, références, unicité) a été faite **par relecture**, pas par un outil.

### Décisions attendues (utilisateur)

Voir CONCEPTION.md §12 :
1. Vite au lieu de Next.js.
2. Fusion Dashboard + Today.
3. Santé minimale dans le MVP ; Projects et Insights reportés.
4. **Appareil principal** (téléphone ou ordinateur ?).
5. `dayStartHour` par défaut.
6. Dépôt dédié (reporté).
7. Tutoiement.
8. Palette et typographie.

### Points pour la revue ChatGPT

- Le choix de réutiliser la ligne pour `HabitLog`, `WeeklyReview` et `Measurement` (index unique + suppression douce) mérite une contre-vérification.
- La règle voyage (jour vécu deux fois ou sauté) est acceptée et non corrigée : est-ce suffisant ?
- Sauvegarde automatique limitée à Chrome/Edge sur ordinateur : rien d'équivalent sur iPhone dans le MVP.

### Prochaine étape

Seconde revue de ChatGPT. Aucun développement avant validation.

---

## 2026-12-21 — Point de synchronisation (reprise de session)

- **Statut :** aucune nouvelle demande à traiter.
- **Résumé :**
  - Branche locale synchronisée avec `origin/claude/life-os-design-4ed6bz` (commit `c85a12a`, aucun écart, aucun travail local non enregistré).
  - INBOX relue intégralement : la seule demande, « Revoir le dossier de conception », est déjà traitée (voir l'entrée précédente). La seconde revue de ChatGPT n'a pas encore été déposée.
  - Aucune modification de la conception dans cette session.
- **Fichiers modifiés :** `coordination/OUTBOX.md` (cette entrée), `coordination/STATUS.md`.
- **Tests réellement exécutés :** `docs/verifications/run-checks.sh`. Europe/Paris 44/44 OK ; America/New_York, Pacific/Auckland et UTC 40/40 OK chacun.
- **Décisions attendues :** inchangées (CONCEPTION.md §12).
- **Prochaine étape :** seconde revue ChatGPT dans INBOX. Aucun développement avant validation.

---

## 2026-12-21 — Traitement de la seconde revue ChatGPT → CONCEPTION.md v3

- **Statut :** terminé. La conception v3 attend la validation explicite de l'utilisateur, et une éventuelle 3e revue de ChatGPT.
- **Aucun code applicatif, aucun déploiement, aucun nouveau dépôt.** Branche synchronisée par avance rapide depuis `74e690c`, sans conflit.

### 1. Points corrigés

| Point de la revue | Correction | Section |
|---|---|---|
| **A. Sommeil (haute)** | Stockage en `bedtimeAt` / `wakeAt` (instants UTC) + `timeZone` IANA. Conversion explicite date + heure + fuseau → instant (`resolveWallTime`, fondée sur `Intl`, indépendante du fuseau du processus). Heure **ambiguë** : choix demandé (1re occurrence présélectionnée), enregistrement impossible sans choix. Heure **inexistante** : refus + suggestion (02:30 → 03:30), jamais de décalage silencieux. Durée = `wakeAt − bedtimeAt`, recalculée à chaque modification. Le type `LocalDateTime` est supprimé. | §4.2, §6.2, §6.4 |
| **B. Sauvegarde (haute)** | `lastExportGeneratedAt` (fichier produit et relu, **pas une preuve**) distingué de `lastBackupConfirmedAt` (`confirmedVia` = `user` ou `auto-folder`). Question « As-tu bien enregistré le fichier ? » après l'export. Rappel fondé uniquement sur la sauvegarde confirmée. Sauvegarde automatique **opportuniste** : seulement quand l'app est active (lancement, retour au premier plan, 50 modifications), **jamais à la fermeture ni en arrière-plan**. Succès seulement après relecture et empreinte vérifiée. États `needs-permission` et `error`, sans jamais modifier la date confirmée. Fenêtre de perte décrite, **sans borne théorique maximale**. | §5.1, §5.2, §5.5 |
| **C. DCG (haute)** | Vérification entité par entité : Area, Goal (mode étapes), Milestone.dueDate, Task.milestoneId et Habit suffisent, **sauf** pour le statut d'une UE et les résultats par session. Extension minimale : `Milestone.kind = 'exam'` + `attempts[]` inclus (pas de nouvelle table, pas de nouvelle référence) + `Event.milestoneId`. Statut d'UE **dérivé** (validée, épreuve prévue, à repasser, à préparer). Section générique « Échéances » dans Aujourd'hui et dans le bilan. Exemple de configuration fourni. **Aucune liste d'UE pré-remplie**, aucun calcul réglementaire, pas de module Projets. | §7.3, §7.2 |
| **D. `Task.projectId` (moyenne)** | Retiré du schéma MVP, comme `Event.projectId`. Il sera ajouté par une migration avec la table `Project`. Un import contenant `projectId` est refusé (schéma strict). Le tableau des références est complété : Task et Event → Milestone, Goal → Area, et liens inclus. | §4.2, §4.5 |
| **E. Index uniques (moyenne)** | Tableau par entité (HabitLog, Measurement, SleepLog, WeeklyReview, Area) : comportement si la ligne est active, si elle est en corbeille, après purge, et ce qui est perdu en cas de remplacement (annoncé dans la confirmation). | §4.3 |
| **F. Fréquences (moyenne)** | Périodes et segments ; cible au prorata `min(disponibles, arrondi(X × disponibles ÷ jours de la période))` ; jour off neutre ; période en cours comptée seulement si déjà réussie ; changement de `ScheduleVersion` = découpage en segments ; régularité sur 30 jours, série, meilleure série, total. 6 exemples chiffrés. | §4.8 |
| **§2 Couverture des contrôles** | Nouveau `rules.mjs` (implémentations de référence) + `conception-checks.mjs` réécrit. Le texte distingue « contrôles de règles exécutés » et « tests applicatifs à écrire ». Les écarts signalés (01:59, sommeil dépendant de `Date` et du fuseau du processus, voyage) sont corrigés. Liste explicite de ce qui n'est **pas** couvert. | §6.6, §11.2 |
| **§3 Documentation** | Voyage : exemples « jour sauté » (Los Angeles → Auckland) et « jour vécu deux fois » (Auckland → Los Angeles), effet sur le bilan. Données locales non chiffrées. Validation des événements (`allDay`, `start`, `end`, `endDate`, durée maximale, fuseau valide) et traitement des heures ambiguës ou inexistantes pour les événements. | §6.5, §5.1, §6.4, §10 |

### 2. Désaccords ou nuances

Pas de désaccord de fond. Trois nuances assumées, à contester si besoin :
1. **Sauvegarde automatique = sauvegarde confirmée, sans confirmation de l'utilisateur.** Une écriture dans le dossier choisi, **relue avec empreinte vérifiée**, est une preuve de copie hors du navigateur. Je la compte donc comme confirmée (`confirmedVia = 'auto-folder'`). Elle ne prouve pas la synchronisation cloud de ce dossier, et l'interface le dit.
2. **DCG : résultats structurés plutôt que notes libres.** La revue proposait « notes libres ou jalons ». J'ai choisi une petite structure incluse (`attempts`), car le statut « à repasser » et l'historique des sessions sont au cœur du besoin, et des notes libres ne permettent pas d'afficher un statut fiable. Le coût est faible : pas de table, pas de référence.
3. **Tests « avant l'implémentation ».** J'ai ajouté les contrôles de règles prioritaires (unicité, fréquences, sommeil, sauvegarde), mais l'unicité y est **simulée**. Simuler davantage Dexie, IndexedDB, les migrations ou l'import avant d'écrire le code aurait peu de valeur. Ces tests réels sont planifiés au début de l'étape 1.

### 3. Décisions qui demandent l'arbitrage de l'utilisateur

Voir CONCEPTION.md §12. Nouvelles en v3 :
- **3 bis :** forme de l'intégration du DCG (UE = étape d'examen + tentatives).
- **3 ter :** question de confirmation après chaque export.
- **3 quater :** série d'habitude stricte mais secondaire, sans jokers dans le MVP.

Toujours ouvertes :
- Vite au lieu de Next.js.
- Fusion Dashboard + Today.
- Périmètre Santé, Projects et Insights.
- **Appareil principal.**
- `dayStartHour` par défaut.
- Dépôt dédié (reporté).
- Tutoiement.
- Palette.

### Fichiers modifiés

- `docs/CONCEPTION.md` : v3. Sections 0, 4.1, 4.2, 4.3, 4.5, nouvelle 4.8, 5.1, 5.2, 5.5, 6.2, 6.4, 6.5, 6.6, 7, nouvelle 7.3, 10, 11, 12, 13.
- `docs/verifications/rules.mjs` (nouveau), `docs/verifications/conception-checks.mjs` (réécrit). `run-checks.sh` inchangé.
- `coordination/INBOX.md` : revue marquée traitée.
- `coordination/OUTBOX.md`, `coordination/STATUS.md`.

### Tests réellement exécutés

- `docs/verifications/run-checks.sh` (Node 22) : **82/82 OK sous chacun des TZ** Europe/Paris, America/New_York, Pacific/Auckland et UTC.
- Par groupe : objectifs 8, dates 9, fuseaux 6, sommeil 9, voyage 3, habitudes 11, unicité 7, sauvegarde 8, contrastes 21.
- **Contrôle des contrôles :** 5 erreurs introduites volontairement dans une copie de `rules.mjs` (arrondi au supérieur, jour off non neutre, ambiguïté ignorée, export compté comme sauvegarde, nouvelle ligne au lieu de réutilisation). Chacune a fait échouer au moins un contrôle.
- **Non exécuté / non couvert :** Dexie/IndexedDB réel (unicité seulement simulée), Zod, transactions, migrations, export/import et empreinte, API File System Access réelle, interface, Safari/iPhone. Tous sont prévus à partir de l'étape 1 (§11.2).

### Prochaine étape

Validation explicite de la v3 par l'utilisateur, après une 3e revue de ChatGPT s'il le souhaite. Aucun développement avant cette validation.
