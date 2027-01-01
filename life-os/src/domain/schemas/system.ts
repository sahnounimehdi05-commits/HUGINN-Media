/** Singletons Settings et Meta (id fixe, jamais supprimés). */
import { z } from 'zod';
import { Instant, Id } from './common';

const AutoStatus = z.enum(['unsupported', 'off', 'ok', 'needs-permission', 'error']);
export const BackupStateSchema = z.strictObject({
  lastExportGeneratedAt: Instant.nullable(),
  lastBackupConfirmedAt: Instant.nullable(),
  confirmedVia: z.enum(['user', 'auto-folder']).nullable(),
  changesSinceConfirmed: z.number().int().min(0),
  auto: z.strictObject({
    enabled: z.boolean(), status: AutoStatus, folderName: z.string().max(200).nullable(), lastSuccessAt: Instant.nullable(),
    lastError: z.enum(['permission-denied', 'permission-expired', 'write-interrupted', 'verify-failed', 'io-error']).nullable(),
  }),
});

export const SettingsSchema = z.strictObject({
  id: z.literal('settings'),
  updatedAt: Instant,
  displayName: z.string().trim().max(60),
  weekStartsOn: z.union([z.literal(1), z.literal(7)]),
  dayStartHour: z.number().int().min(0).max(6),
  theme: z.enum(['system', 'jour', 'soir']),
  backupReminderDays: z.number().int().min(1).max(90),
  backup: BackupStateSchema,
});
export const MetaSchema = z.strictObject({
  id: z.literal('meta'),
  updatedAt: Instant,
  schemaVersion: z.number().int().min(1),
  deviceId: Id,
  installedAt: Instant,
});
export type Settings = z.infer<typeof SettingsSchema>;
export type Meta = z.infer<typeof MetaSchema>;
