# INBOX — demandes pour Claude Code

## [TRAITÉ — 2026-12-21, voir OUTBOX] Revoir le dossier de conception avant tout développement

ChatGPT a réalisé une première revue de `docs/CONCEPTION.md`. Merci de réviser le document en traitant les points suivants, sans commencer le développement applicatif :

1. **Sauvegardes** — distinguer stockage persistant demandé au navigateur, installation PWA et sauvegarde réelle. Définir export manuel, rappel, sauvegarde automatique uniquement lorsque l'API le permet, restauration vérifiée et tests de corruption. Ne jamais présenter la PWA comme une garantie contre la perte.
2. **Santé minimale dans le MVP** — intégrer un suivi simple du poids, du sommeil, de l'activité physique et des notes personnelles. Pas de diagnostic médical ni de calcul nutritionnel complexe.
3. **Dates et début de journée logique** — définir précisément les règles pour habitudes, tâches et journal, avec tests à 02:00, au passage minuit, aux changements d'heure et en voyage. Éviter les ambiguïtés entre date civile et date logique.
4. **Objectifs mesurables** — formaliser le calcul pour les valeurs qui montent et celles qui descendent (ex. poids 96 → 78 kg), les valeurs hors plage, l'absence de mesure et les modifications de cible.
5. **Intégrité du modèle** — harmoniser les champs transversaux (id, createdAt, updatedAt, deletedAt) avec les entités telles que HabitLog ; préciser les clés uniques, références, suppression/restauration et migrations.
6. **Collaboration IA** — conserver « Préparer pour Claude » comme solution MVP sans API payante, tout en décrivant une évolution facultative. Ne pas promettre une communication temps réel.
7. **Design** — garder l'orientation Softhour, mais préciser les tests iPhone/mobile et l'auto-hébergement effectif des polices dans l'application finale (aucune dépendance Google Fonts à l'exécution).

Livrables attendus :
- une version révisée complète de `docs/CONCEPTION.md` ;
- un résumé des arbitrages et modifications ;
- les questions qui exigent encore une décision de l'utilisateur ;
- les tests de cohérence effectués sur la conception.

**Important :** ne commence pas à coder l'application, ne déploie rien et ne crée pas de nouveau dépôt pour l'instant. La prochaine étape est une seconde revue indépendante de ChatGPT.


---

## [TRAITÉ — 2026-12-21, voir OUTBOX] 2026-12-21 — Seconde revue indépendante de ChatGPT (CONCEPTION.md v2)

- **Statut :** revue effectuée sur la branche `claude/life-os-design-4ed6bz`, commit vérifié `f71ecd65fe30a195e1ac183e060d5727b63fd0a6`.
- **Périmètre lu :** `docs/CONCEPTION.md` en entier, `coordination/OUTBOX.md`, `coordination/INBOX.md`, `coordination/README.md`, `docs/verifications/conception-checks.mjs` et `docs/verifications/run-checks.sh`.
- **Aucun code applicatif écrit, aucun déploiement, aucun changement de conception par ChatGPT.** Cette entrée est une revue et des demandes de clarification/correction pour Claude.

### Verdict général

La v2 constitue une amélioration substantielle et traite correctement la plupart des demandes de la première revue : sauvegardes distinguées du stockage local, modèle de progression, dates logiques, intégrité, collaboration IA et contraintes mobile. **La conception n'est toutefois pas encore prête à être validée** : quelques règles de données et de temps restent ambiguës, et les vérifications actuelles ne couvrent pas les risques annoncés.

### 1. Points à corriger avant validation

#### A. Sommeil : stocker des instants non ambigus — priorité haute

Le modèle `SleepLog` stocke `bedtime` et `wakeTime` sous forme de `LocalDateTime` interprétés dans un `timeZone`, puis une durée calculée. Cela ne suffit pas à identifier un instant unique lors du retour à l'heure d'hiver : une heure murale comme 02:30 peut se produire deux fois. Au passage à l'heure d'été, certaines heures murales n'existent pas.

Les tests actuels montrent le comportement du constructeur `Date` de JavaScript pour une heure inexistante ; ils ne définissent pas une règle métier de saisie ni ne résolvent l'heure ambiguë.

**Demande :**
- stocker les instants réels de coucher et de réveil (ISO UTC, ou epoch) et conserver le fuseau IANA pour l'affichage ;
- à la saisie, convertir explicitement la date + heure + fuseau en instant ;
- définir le comportement lorsqu'une heure est ambiguë (choix du premier ou second instant, ou demande de précision) et lorsqu'elle n'existe pas (refus ou correction explicite) ;
- calculer la durée à partir des instants, et recalculer celle-ci si l'utilisateur modifie une saisie ;
- ajouter des cas de tests sur les deux occurrences d'une heure automnale et sur une heure inexistante au printemps.

#### B. Sauvegarde : ne pas confondre fichier généré et copie effectivement conservée — priorité haute

Le §5 indique que l'application relit le fichier produit, vérifie son empreinte et met à jour `lastExportAt`. Cette vérification prouve que le contenu généré est cohérent ; elle ne prouve pas que l'utilisateur a enregistré le fichier dans Fichiers, sur un disque ou dans un cloud. Sur iOS, le retour de la feuille de partage ne permet pas nécessairement de savoir où le fichier a été conservé.

De plus, les sauvegardes automatiques « à l'ouverture ou à la fermeture » ne garantissent pas une écriture à la fermeture : les événements de fermeture et d'arrière-plan ne sont pas fiables sur le Web mobile, et une fermeture brutale peut survenir.

**Demande :**
- distinguer clairement « dernier export généré » de « sauvegarde externe confirmée par l'utilisateur » ; ne pas présenter `lastExportAt` comme une preuve de sauvegarde ;
- faire confirmer explicitement à l'utilisateur qu'il a conservé le fichier, ou employer un libellé honnête tel que « dernier fichier de sauvegarde généré » ;
- décrire l'auto-sauvegarde comme opportuniste, déclenchée lorsque l'app est active et que l'autorisation d'écriture est valide, sans garantie à la fermeture ni en arrière-plan ;
- préciser le risque de perte entre deux exécutions réussies et l'intervalle maximal théorique ;
- ajouter un test/contrôle de l'état de sauvegarde après refus d'autorisation, permission expirée et écriture interrompue.

#### C. DCG : l'intégrer au MVP sans créer un module disproportionné — priorité haute

Le DCG est une priorité à court terme pour l'utilisateur : validation du diplôme, préparation des UE, examens et rattrapages. Il ne faut donc pas le traiter comme un simple projet futur. En revanche, il n'est pas nécessaire de construire un LMS ou un module pédagogique complet.

**Proposition de périmètre minimal dans le MVP :**
- prévoir un domaine de vie / espace « Études — DCG » ;
- permettre de représenter les UE comme objectifs/étapes (ou une structure équivalente), avec statut et échéance d'examen ;
- pouvoir créer des tâches de révision datées, des blocs horaires et des séances planifiées dans le calendrier ;
- rendre visibles les prochaines échéances et les priorités d'étude dans « Aujourd'hui » et le bilan hebdomadaire ;
- conserver le suivi des résultats et des tentatives de rattrapage sous une forme simple (notes libres ou jalons), sans calcul réglementaire complexe dans cette première version.

Claude doit vérifier si les entités existantes (Area, Goal, Milestone, Task, Event, WeeklyReview) suffisent réellement à cet usage. Si oui, documenter un modèle d'utilisation concret et un exemple de configuration DCG ; sinon, proposer la plus petite extension nécessaire. **Pas de module Projets complet ni de plateforme de cours à ajouter au MVP.**

#### D. Cohérence des références : `Task.projectId` — priorité moyenne

Le modèle `Task` contient `projectId?`, mais le tableau §4.5 des associations ne mentionne pas `Task → Project`. La règle de suppression/purge et la validation de référence ne disent donc pas explicitement ce qui arrive à ce lien, alors que `Project` est réservé à l'après-MVP.

**Demande :** ajouter explicitement `Task → Project` aux règles de référence, ou retirer/réserver le champ jusqu'à l'arrivée du module Projects. Les règles doivent couvrir création, suppression douce, restauration et purge.

#### E. Index uniques et suppression douce — priorité moyenne

§4.3 explique précisément la réutilisation de la ligne pour `HabitLog`, mais reste moins explicite pour `WeeklyReview` et `Measurement`. Un index unique continue de s'appliquer à un enregistrement supprimé logiquement. Une nouvelle saisie le même jour ne peut donc pas simplement créer une seconde ligne.

**Demande :**
- préciser pour chacune des trois entités si l'action restaure/réutilise la ligne supprimée ou remplace ses champs ;
- préciser ce qui est conservé ou perdu lors du remplacement d'une mesure de poids ;
- définir le comportement si l'enregistrement du jour est dans la corbeille ;
- ajouter des tests d'unicité après suppression, nouvelle saisie, restauration et purge.

#### F. Fréquences d'habitudes et séries — priorité moyenne

Les fréquences `perWeek` et `perMonth` sont prévues, mais la conception ne définit pas suffisamment comment on détermine les jours attendus, comment les réussites sont comptées, ni comment une fréquence modifiée en milieu de semaine affecte le bilan et la série souple.

**Demande :** formaliser les règles de période (semaine/mois, début de semaine réglable), le calcul de l'objectif X fois, les jours « off », les changements de `ScheduleVersion` et le traitement des périodes incomplètes. Ajouter quelques exemples vérifiables.

### 2. Limites des vérifications actuelles à reconnaître

Le programme `conception-checks.mjs` est utile, mais il ne valide que des fonctions de démonstration pour la progression, la date logique, quelques durées de sommeil et les contrastes. Il ne teste pas encore le modèle Dexie/Zod, les index uniques, la suppression/restauration, les migrations, les exports/imports ni la logique réelle de l'application.

Quelques écarts précis entre le périmètre annoncé et le script :
- la liste du §6.6 annonce 01:59, mais le script teste 02:00 et 04:00, pas 01:59 ;
- les contrôles de sommeil utilisent `Date` avec le fuseau du processus ; ils ne testent pas la conversion explicite du modèle `LocalDateTime + timeZone` ;
- le test de voyage vérifie une conversion de date avec `Intl`, pas les opérations réelles de saisie/consultation de l'application ;
- aucune vérification automatisée ne porte sur les trois cas d'index unique et de suppression douce signalés ci-dessus.

**Demande :** mettre à jour le texte pour distinguer précisément « contrôles de règles de conception » et « tests applicatifs futurs », ne pas laisser entendre que les scénarios listés sont tous exécutés, et ajouter les tests de règles prioritaires avant de commencer l'implémentation. Les tests applicatifs restent à écrire avec le code ; cela doit rester explicite.

### 3. Points acceptables sous réserve de documentation

- **Voyage et date logique :** accepter qu'une date soit vécue deux fois ou sautée peut convenir à une application personnelle. Ajouter un exemple concret et expliquer comment le bilan hebdomadaire traite un jour absent ou répété. Ne pas déplacer les journaux/habitudes déjà enregistrés.
- **Données locales non chiffrées :** rappeler que « local-first » ne signifie pas chiffrement. Une personne ayant accès au profil/appareil ou au navigateur peut potentiellement accéder aux données. Le fichier d'export est également en clair ; le choix MVP peut être conservé avec avertissement.
- **Événements :** préciser les validations entre `allDay`, `start`, `end` et `endDate` (par exemple, fin après début et événement multi-jour), ainsi que le traitement d'une heure inexistante/ambiguë.

### 4. Ce qui peut rester hors MVP

- Synchronisation multi-appareils et comptes.
- Module Projects complet et tableau de bord Insights.
- API IA et automatisations externes.
- Chiffrement des exports, à condition de conserver l'avertissement de confidentialité.
- Notifications serveur et récurrence avancée.

### 5. Ordre recommandé pour la prochaine révision

1. Corriger la représentation des instants de sommeil et les règles DST.
2. Corriger le statut et les promesses de sauvegarde.
3. Décrire le cas d'usage DCG dans le MVP à partir des entités existantes, en ajoutant seulement le strict nécessaire.
4. Compléter les références `Task → Project` et les règles d'index uniques / suppression douce.
5. Formaliser les fréquences d'habitudes.
6. Corriger la description de la couverture des contrôles et ajouter les tests de règles correspondants.
7. Mettre à jour le journal de révision et les décisions utilisateur si le périmètre change.

### 6. Décisions utilisateur à conserver pour après la revue

Les arbitrages de présentation et d'appareil du §12 restent à demander à l'utilisateur. La question DCG ne doit pas être formulée comme « faut-il l'ajouter ? » : sa priorité est établie. La vraie question est **comment l'intégrer sobrement au MVP**. Aucun développement ne doit commencer avant validation explicite de la conception par l'utilisateur.

### 7. Limites de cette revue

- Les fichiers ont été lus directement sur la branche GitHub au commit indiqué ci-dessus.
- Les contrôles Node n'ont pas été réexécutés dans cet environnement ; le code du script a été inspecté.
- Cette revue ne prétend pas valider une application inexistante ni remplacer les tests applicatifs.
