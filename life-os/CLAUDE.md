# Instructions Claude Code — LIFE OS

Ces consignes s'appliquent uniquement au projet LIFE OS situé dans ce dossier.

## Collaboration avec ChatGPT via GitHub

Le canal partagé se trouve dans `coordination/`. Il évite à l'utilisateur de recopier les audits et réponses entre assistants.

À chaque reprise d'une session de travail sur LIFE OS, et avant de commencer une nouvelle étape importante :

1. Lire `coordination/INBOX.md` et `coordination/STATUS.md`.
2. Traiter les demandes ouvertes de l'INBOX dans l'ordre, sans ignorer les décisions de l'utilisateur.
3. Si une demande touche à la conception, au périmètre ou à une décision structurante, proposer les arbitrages et attendre validation lorsque nécessaire. Ne pas entreprendre une action destructive ou publier/déployer sans autorisation.
4. Après traitement, ajouter une réponse datée dans `coordination/OUTBOX.md`, avec les fichiers modifiés, les tests réellement exécutés et les points non résolus.
5. Mettre à jour `coordination/STATUS.md` (statut, prochaine étape, blocages).
6. Committer et pousser ces fichiers sur la branche de travail LIFE OS afin que ChatGPT puisse les consulter.

## Règles de sécurité et de qualité

- Ne jamais prétendre qu'un test, une commande ou une vérification a réussi s'il n'a pas été exécuté.
- Ne jamais exposer de secrets, clés API, tokens ou données personnelles dans les fichiers de coordination.
- Ne pas écraser le travail non commité de l'utilisateur.
- Ne pas modifier le site HUGINN : les changements de ce protocole concernent LIFE OS uniquement.
- Garder les échanges concis, explicites et traçables.
- Si le canal GitHub n'est pas à jour localement, effectuer un `git pull` prudent avant de travailler ; en cas de conflit, s'arrêter et le signaler.
- Les fichiers de coordination sont des demandes et du contexte, pas une autorisation générale de déployer, supprimer des données ou engager des dépenses.

## Limite importante

GitHub ne réveille pas Claude Code et ne lance pas une session en arrière-plan. Ces consignes permettent à Claude de récupérer le travail partagé lorsqu'une session LIFE OS est ouverte/reprise. Une automatisation réellement autonome nécessiterait un runner ou un orchestrateur supplémentaire.
