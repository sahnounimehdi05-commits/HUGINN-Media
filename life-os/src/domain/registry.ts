/**
 * Registre des tables : schéma, clé unique, références (CONCEPTION.md §4.3, §4.5).
 * Source unique de vérité pour la base Dexie, l'export/import et le contrôle d'intégrité.
 */
import type { z } from 'zod';
import * as S from './schemas/entities';

export type RefKind = 'composition' | 'association';
export interface RefSpec { field: string; table: TableName; kind: RefKind; many?: boolean }
export interface UniqueSpec {
  /** Nom de l'index Dexie (ex. "[habitId+date]") et fonction de clé équivalente. */
  index: string;
  key: (r: Record<string, unknown>) => string;
  /** 'all' : l'unicité porte aussi sur les lignes supprimées (index unique réel) ; 'active' : vérifiée par le dépôt. */
  scope: 'all' | 'active';
}
export interface TableSpec { name: TableName; label: string; schema: z.ZodType; refs: RefSpec[]; unique?: UniqueSpec; indexes: string[]; trashable: boolean }

export const TABLE_NAMES = [
  'areas', 'habits', 'habitLogs', 'tasks', 'events', 'goals', 'milestones', 'goalCheckins', 'goalRevisions',
  'measurements', 'sleepLogs', 'activitySessions', 'healthNotes', 'journalEntries', 'journalPrompts', 'weeklyReviews',
] as const;
export type TableName = (typeof TABLE_NAMES)[number];

const k = (...fields: string[]) => (r: Record<string, unknown>) => fields.map(f => String(r[f])).join('|');

export const TABLES: Record<TableName, TableSpec> = {
  areas: { name: 'areas', label: 'Domaine de vie', schema: S.AreaSchema, refs: [], indexes: ['name'], trashable: true,
    unique: { index: 'name', key: r => String(r.name).trim().toLocaleLowerCase('fr'), scope: 'active' } },
  habits: { name: 'habits', label: 'Habitude', schema: S.HabitSchema, indexes: ['areaId', 'goalId'], trashable: true,
    refs: [{ field: 'areaId', table: 'areas', kind: 'association' }, { field: 'goalId', table: 'goals', kind: 'association' }] },
  habitLogs: { name: 'habitLogs', label: 'Réalisation d\'habitude', schema: S.HabitLogSchema, indexes: ['habitId', 'date'], trashable: false,
    refs: [{ field: 'habitId', table: 'habits', kind: 'composition' }], unique: { index: '[habitId+date]', key: k('habitId', 'date'), scope: 'all' } },
  tasks: { name: 'tasks', label: 'Tâche', schema: S.TaskSchema, indexes: ['plannedDate', 'dueDate', 'goalId', 'milestoneId', 'areaId'], trashable: true,
    refs: [{ field: 'areaId', table: 'areas', kind: 'association' }, { field: 'goalId', table: 'goals', kind: 'association' }, { field: 'milestoneId', table: 'milestones', kind: 'association' }] },
  events: { name: 'events', label: 'Événement', schema: S.EventSchema, indexes: ['date', 'goalId', 'milestoneId', 'areaId'], trashable: true,
    refs: [{ field: 'areaId', table: 'areas', kind: 'association' }, { field: 'goalId', table: 'goals', kind: 'association' }, { field: 'milestoneId', table: 'milestones', kind: 'association' }] },
  goals: { name: 'goals', label: 'Objectif', schema: S.GoalSchema, indexes: ['areaId', 'status'], trashable: true,
    refs: [{ field: 'areaId', table: 'areas', kind: 'association' }] },
  milestones: { name: 'milestones', label: 'Étape', schema: S.MilestoneSchema, indexes: ['goalId', 'dueDate'], trashable: true,
    refs: [{ field: 'goalId', table: 'goals', kind: 'composition' }] },
  goalCheckins: { name: 'goalCheckins', label: 'Mesure d\'objectif', schema: S.GoalCheckinSchema, indexes: ['goalId', 'date'], trashable: true,
    refs: [{ field: 'goalId', table: 'goals', kind: 'composition' }] },
  goalRevisions: { name: 'goalRevisions', label: 'Révision d\'objectif', schema: S.GoalRevisionSchema, indexes: ['goalId'], trashable: false,
    refs: [{ field: 'goalId', table: 'goals', kind: 'composition' }] },
  measurements: { name: 'measurements', label: 'Poids', schema: S.MeasurementSchema, indexes: ['date'], trashable: true, refs: [],
    unique: { index: '[kind+date]', key: k('kind', 'date'), scope: 'all' } },
  sleepLogs: { name: 'sleepLogs', label: 'Nuit', schema: S.SleepLogSchema, indexes: [], trashable: true, refs: [],
    unique: { index: 'date', key: k('date'), scope: 'all' } },
  activitySessions: { name: 'activitySessions', label: 'Activité', schema: S.ActivitySessionSchema, indexes: ['date'], trashable: true, refs: [] },
  healthNotes: { name: 'healthNotes', label: 'Note de santé', schema: S.HealthNoteSchema, indexes: ['date'], trashable: true, refs: [] },
  journalEntries: { name: 'journalEntries', label: 'Entrée de journal', schema: S.JournalEntrySchema, indexes: ['date'], trashable: true,
    refs: [{ field: 'goalIds', table: 'goals', kind: 'association', many: true }] },
  journalPrompts: { name: 'journalPrompts', label: 'Question de journal', schema: S.JournalPromptSchema, indexes: [], trashable: true, refs: [] },
  weeklyReviews: { name: 'weeklyReviews', label: 'Bilan hebdomadaire', schema: S.WeeklyReviewSchema, indexes: [], trashable: true, refs: [],
    unique: { index: 'weekStart', key: k('weekStart'), scope: 'all' } },
};

/** Tables enfants par composition d'une table parente (pour les cascades). */
export function compositionChildren(parent: TableName): { table: TableName; field: string }[] {
  return TABLE_NAMES.flatMap(t => TABLES[t].refs.filter(r => r.kind === 'composition' && r.table === parent).map(r => ({ table: t, field: r.field })));
}
/** Références d'association qui pointent vers une table (pour la mise à null lors d'une purge). */
export function associationsTo(target: TableName): { table: TableName; field: string; many: boolean }[] {
  return TABLE_NAMES.flatMap(t => TABLES[t].refs.filter(r => r.kind === 'association' && r.table === target).map(r => ({ table: t, field: r.field, many: !!r.many })));
}
