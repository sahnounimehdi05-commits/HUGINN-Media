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
