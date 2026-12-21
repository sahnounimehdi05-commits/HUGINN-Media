# Canal de collaboration ChatGPT ↔ Claude — LIFE OS

Ce dossier est le point de passage partagé entre les assistants.

- `INBOX.md` : demandes et audits à traiter par Claude.
- `OUTBOX.md` : réponses de Claude, changements et tests.
- `STATUS.md` : état courant et prochaine étape.

## Cycle de travail

1. ChatGPT ajoute une demande dans INBOX.
2. Claude lit INBOX au début/reprise de son travail LIFE OS.
3. Claude traite la demande, documente son retour dans OUTBOX et actualise STATUS.
4. ChatGPT lit OUTBOX et effectue une revue indépendante.
5. ChatGPT ajoute les éventuelles demandes suivantes dans INBOX.

L'utilisateur n'a normalement plus à copier-coller le contenu des échanges. Il peut toutefois être nécessaire de lancer/reprendre Claude Code et de synchroniser la branche Git.

Ce mécanisme est asynchrone : il ne lance pas Claude Code lorsque celui-ci est fermé.
