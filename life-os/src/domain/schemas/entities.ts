/**
 * Schémas Zod de toutes les entités du MVP (CONCEPTION.md §4.2), schéma de données v1.
 * Stricts : un champ inconnu est refusé (ex. projectId, §4.5).
 */
import { z } from 'zod';
import {
  ColorToken, FiniteNumber, Id, Instant, LocalDate, Rating, TimeZone, WallTime, entity, text, title,
} from './common';

// ── Transversal
export const AreaSchema = entity({ name: z.string().trim().min(1).max(60), colorToken: ColorToken, icon: text(40), order: z.number().int(), archivedAt: Instant.nullable() });

// ── Habitudes
const Frequency = z.discriminatedUnion('type', [
  z.strictObject({ type: z.literal('daily') }),
  z.strictObject({ type: z.literal('weekdays'), days: z.array(z.number().int().min(1).max(7)).min(1).max(7) }),
  z.strictObject({ type: z.literal('perWeek'), count: z.number().int().min(1).max(7) }),
  z.strictObject({ type: z.literal('perMonth'), count: z.number().int().min(1).max(31) }),
]);
const ScheduleVersion = z.strictObject({ from: LocalDate, frequency: Frequency });
export const HabitSchema = entity({
  title, description: text(2000).optional(), areaId: Id.nullable(), goalId: Id.nullable(), icon: text(40), colorToken: ColorToken, order: z.number().int(),
  target: z.discriminatedUnion('kind', [
    z.strictObject({ kind: z.literal('check') }),
    z.strictObject({ kind: z.literal('quantity'), amount: FiniteNumber.positive(), unit: z.string().trim().min(1).max(20) }),
  ]),
  schedule: z.array(ScheduleVersion).min(1, { error: 'au moins une fréquence' }).refine(
    s => s.every((v, i) => i === 0 || s[i - 1]!.from < v.from), { error: 'fréquences non triées ou en double' }),
  startDate: LocalDate, archivedAt: Instant.nullable(),
});
export const HabitLogSchema = entity({ habitId: Id, date: LocalDate, value: FiniteNumber.min(0), status: z.enum(['done', 'skipped']), note: text(500).optional() });

// ── Tâches & événements
export const TaskSchema = entity({
  title, notes: text(5000).optional(), status: z.enum(['todo', 'done', 'cancelled']), priority: z.enum(['high', 'normal', 'low']),
  plannedDate: LocalDate.nullable(), dueDate: LocalDate.nullable(),
  timeBlock: z.strictObject({ start: WallTime, durationMin: z.number().int().min(5).max(1440) }).nullable(),
  areaId: Id.nullable(), goalId: Id.nullable(), milestoneId: Id.nullable(), completedAt: Instant.nullable(), order: z.number(),
  checklist: z.array(z.strictObject({ id: Id, text: z.string().trim().min(1).max(300), done: z.boolean() })).max(100),
}).refine(t => !t.timeBlock || t.plannedDate, { error: 'un bloc horaire exige une date planifiée', path: ['timeBlock'] });

export const EventSchema = entity({
  title, notes: text(5000).optional(), location: text(200).optional(), date: LocalDate, allDay: z.boolean(),
  start: WallTime.nullable(), end: WallTime.nullable(), endDate: LocalDate.nullable(), timeZone: TimeZone,
  areaId: Id.nullable(), goalId: Id.nullable(), milestoneId: Id.nullable(), recurrence: z.null(),
}).superRefine((e, ctx) => {
  const issue = (message: string, path: string) => ctx.addIssue({ code: 'custom', message, path: [path] });
  if (e.endDate && e.endDate < e.date) issue('la date de fin précède la date de début', 'endDate');
  if (e.endDate && (Date.parse(e.endDate) - Date.parse(e.date)) / 86_400_000 > 31) issue('durée supérieure à 31 jours', 'endDate');
  if (e.allDay) {
    if (e.start || e.end) issue('un événement « toute la journée » n\'a pas d\'heures', 'start');
  } else {
    if (!e.start) issue('heure de début requise', 'start');
    if (e.start && e.end && (!e.endDate || e.endDate === e.date) && e.end <= e.start) issue('la fin doit être après le début', 'end');
  }
});

// ── Objectifs
export const GoalSchema = entity({
  title, why: text(2000).optional(), horizon: z.enum(['short', 'medium', 'long']), status: z.enum(['active', 'paused', 'achieved', 'released']),
  areaId: Id.nullable(), startDate: LocalDate, targetDate: LocalDate.nullable(), progressMode: z.enum(['milestones', 'metric', 'manual']),
  metric: z.strictObject({ unit: z.string().trim().min(1).max(20), baseline: FiniteNumber, target: FiniteNumber, source: z.enum(['checkins', 'weight']), decimals: z.number().int().min(0).max(2) })
    .refine(m => m.baseline !== m.target, { error: 'point de départ et cible identiques' }).nullable(),
  closedAt: Instant.nullable(), closingNote: text(2000).optional(),
}).refine(g => g.progressMode !== 'metric' || g.metric, { error: 'le mode mesurable exige un indicateur', path: ['metric'] });

const ExamAttempt = z.strictObject({
  id: Id, session: z.string().trim().min(1).max(80), date: LocalDate.nullable(), outcome: z.enum(['planned', 'passed', 'failed', 'absent']),
  score: FiniteNumber.nullable(), scoreMax: FiniteNumber.positive().nullable(), note: text(1000).optional(),
});
export const MilestoneSchema = entity({
  goalId: Id, title, dueDate: LocalDate.nullable(), doneAt: Instant.nullable(), order: z.number(),
  kind: z.enum(['step', 'exam']), attempts: z.array(ExamAttempt).max(20),
}).refine(m => m.kind === 'exam' || m.attempts.length === 0, { error: 'seule une étape d\'examen a des tentatives', path: ['attempts'] });
export const GoalCheckinSchema = entity({ goalId: Id, date: LocalDate, value: FiniteNumber, note: text(500).optional() });
export const GoalRevisionSchema = entity({ goalId: Id, date: LocalDate, field: z.enum(['baseline', 'target', 'unit', 'progressMode']), from: z.union([FiniteNumber, z.string()]), to: z.union([FiniteNumber, z.string()]), reason: text(500).optional() });

// ── Santé
export const MeasurementSchema = entity({ kind: z.literal('weight'), date: LocalDate, value: FiniteNumber.min(20).max(400), note: text(500).optional() });
export const SleepLogSchema = entity({
  bedtimeAt: Instant, wakeAt: Instant, timeZone: TimeZone, date: LocalDate, durationMin: z.number().int().min(1).max(1200),
  quality: Rating.nullable(), note: text(500).optional(),
}).refine(s => Math.round((Date.parse(s.wakeAt) - Date.parse(s.bedtimeAt)) / 60_000) === s.durationMin, { error: 'durée incohérente avec les instants', path: ['durationMin'] });
export const ActivitySessionSchema = entity({ date: LocalDate, type: z.string().trim().min(1).max(60), durationMin: z.number().int().min(1).max(1440), effort: Rating.nullable(), distanceKm: FiniteNumber.min(0).max(1000).nullable(), note: text(500).optional() });
export const HealthNoteSchema = entity({ date: LocalDate, text: z.string().trim().min(1).max(5000), tags: z.array(z.string().trim().min(1).max(40)).max(20) });

// ── Journal
export const JournalEntrySchema = entity({
  date: LocalDate, title: text(200).optional(), body: z.string().max(100_000),
  prompts: z.array(z.strictObject({ question: z.string().max(500), answer: z.string().max(20_000) })).max(20),
  mood: Rating.nullable(), tags: z.array(z.string().trim().min(1).max(40)).max(30), goalIds: z.array(Id).max(20),
});
export const JournalPromptSchema = entity({ text: z.string().trim().min(1).max(500), active: z.boolean(), order: z.number() });

// ── Bilan hebdomadaire
export const WeeklyReviewSchema = entity({
  weekStart: LocalDate, status: z.enum(['draft', 'done']), snapshot: z.record(z.string(), z.unknown()).nullable(),
  wins: z.string().max(20_000), challenges: z.string().max(20_000), lessons: z.string().max(20_000), adjustments: z.string().max(20_000),
  nextPriorities: z.array(z.strictObject({ text: z.string().trim().min(1).max(300), taskId: Id.nullable() })).max(20),
  completedAt: Instant.nullable(),
});
