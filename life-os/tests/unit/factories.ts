/** Fabriques d'enregistrements VALIDES pour les tests (jamais utilisées par l'application). */
import { randomUUID } from 'node:crypto';

const T0 = '2027-01-01T08:00:00.000Z';
export const base = (over: Record<string, unknown> = {}) => ({ id: randomUUID(), createdAt: T0, updatedAt: T0, deletedAt: null, deletionId: null, ...over });
export const area = (o = {}) => base({ name: 'Santé', colorToken: 'sage', icon: 'leaf', order: 0, archivedAt: null, ...o });
export const habit = (o = {}) => base({ title: 'Marcher', areaId: null, goalId: null, icon: 'footprints', colorToken: 'sage', order: 0, target: { kind: 'check' }, schedule: [{ from: '2027-01-01', frequency: { type: 'daily' } }], startDate: '2027-01-01', archivedAt: null, ...o });
export const habitLog = (habitId: string, date: string, o = {}) => base({ habitId, date, value: 1, status: 'done', ...o });
export const goal = (o = {}) => base({ title: 'Obtenir le DCG', horizon: 'long', status: 'active', areaId: null, startDate: '2027-01-01', targetDate: null, progressMode: 'milestones', metric: null, closedAt: null, ...o });
export const milestone = (goalId: string, o = {}) => base({ goalId, title: 'UE 1', dueDate: null, doneAt: null, order: 0, kind: 'exam', attempts: [], ...o });
export const task = (o = {}) => base({ title: 'Réviser', status: 'todo', priority: 'normal', plannedDate: null, dueDate: null, timeBlock: null, areaId: null, goalId: null, milestoneId: null, completedAt: null, order: 0, checklist: [], ...o });
export const event = (o = {}) => base({ title: 'Épreuve', date: '2027-05-12', allDay: false, start: '09:00', end: '13:00', endDate: null, timeZone: 'Europe/Paris', areaId: null, goalId: null, milestoneId: null, recurrence: null, ...o });
export const emptyDataset = () => ({
  areas: [], habits: [], habitLogs: [], tasks: [], events: [], goals: [], milestones: [], goalCheckins: [], goalRevisions: [],
  measurements: [], sleepLogs: [], activitySessions: [], healthNotes: [], journalEntries: [], journalPrompts: [], weeklyReviews: [],
}) as Record<string, Record<string, unknown>[]>;
