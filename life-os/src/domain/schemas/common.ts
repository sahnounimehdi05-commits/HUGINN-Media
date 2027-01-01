/** Types de valeurs et champs transversaux communs à toutes les entités (CONCEPTION.md §4.1). */
import { z } from 'zod';
import { isValidLocalDate, WALL_TIME_RE } from '../dates';
import { isValidTimeZone } from '../timezones';

export const Id = z.uuid({ error: 'identifiant invalide' });
export const Instant = z.iso.datetime({ error: 'horodatage ISO UTC invalide' });
export const LocalDate = z.string().refine(isValidLocalDate, { error: 'date invalide (AAAA-MM-JJ)' });
export const WallTime = z.string().regex(WALL_TIME_RE, { error: 'heure invalide (HH:mm)' });
export const TimeZone = z.string().refine(isValidTimeZone, { error: 'fuseau IANA invalide' });
export const FiniteNumber = z.number().refine(Number.isFinite, { error: 'nombre invalide' });
export const text = (max: number) => z.string().trim().max(max);
export const title = z.string().trim().min(1, { error: 'titre requis' }).max(200);
export const Rating = z.number().int().min(1).max(5);
export const ColorToken = z.enum(['sage', 'olive', 'sand', 'clay', 'lavender', 'mist', 'rose', 'ochre']);

export const baseFields = {
  id: Id,
  createdAt: Instant,
  updatedAt: Instant,
  deletedAt: Instant.nullable(),
  deletionId: Id.nullable(),
};
export const BASE_KEYS = ['id', 'createdAt', 'updatedAt', 'deletedAt', 'deletionId'] as const;
export type Base = { id: string; createdAt: string; updatedAt: string; deletedAt: string | null; deletionId: string | null };

/** Crée le schéma strict d'une entité : champs transversaux + champs propres, et contrôle updatedAt ≥ createdAt. */
export function entity<S extends z.ZodRawShape>(shape: S) {
  return z.strictObject({ ...baseFields, ...shape }).refine(r => (r as unknown as Base).updatedAt >= (r as unknown as Base).createdAt, {
    error: 'updatedAt antérieur à createdAt', path: ['updatedAt'],
  });
}
