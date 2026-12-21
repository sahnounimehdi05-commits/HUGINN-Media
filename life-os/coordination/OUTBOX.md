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
