/** Erreurs de la couche données, avec des messages lisibles par l'utilisateur. */
export class DataError extends Error {}
export class ValidationFailed extends DataError {
  constructor(public readonly issues: { path: string; message: string }[]) {
    super(`Données invalides : ${issues.map(i => (i.path ? `${i.path} — ${i.message}` : i.message)).join(' ; ')}`);
  }
}
export class BrokenReference extends DataError {}
export class UniqueConflict extends DataError {
  constructor(message: string, public readonly existing: Record<string, unknown>) { super(message); }
}
export class NotFound extends DataError {}
