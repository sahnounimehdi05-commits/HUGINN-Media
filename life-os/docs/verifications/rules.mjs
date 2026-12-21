// Implémentations de RÉFÉRENCE des règles de conception de LIFE OS.
// Ce n'est PAS le code de l'application : ce sont des versions minimales, sans dépendance,
// qui rendent les règles de CONCEPTION.md exécutables et vérifiables avant l'implémentation.
// Le code applicatif réimplémentera ces règles (domain/) avec ses propres tests.

// ───────────────────────── Dates calendaires (LocalDate "AAAA-MM-JJ") ─────────────────────────
const pad = n => String(n).padStart(2, '0');
const fromUTC = ms => { const d = new Date(ms); return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`; };
const toUTC = ld => { const [y, m, d] = ld.split('-').map(Number); return Date.UTC(y, m - 1, d); };
export const addDays = (ld, n) => fromUTC(toUTC(ld) + n * 86_400_000); // arithmétique calendaire pure, indépendante du fuseau
export const diffDays = (a, b) => Math.round((toUTC(b) - toUTC(a)) / 86_400_000);
export const isoWeekday = ld => ((new Date(toUTC(ld)).getUTCDay() + 6) % 7) + 1; // 1 = lundi … 7 = dimanche
export const weekStart = (ld, weekStartsOn = 1) => addDays(ld, -((isoWeekday(ld) - weekStartsOn + 7) % 7));
export const monthStart = ld => ld.slice(0, 8) + '01';
export const daysInMonth = ld => { const [y, m] = ld.split('-').map(Number); return new Date(Date.UTC(y, m, 0)).getUTCDate(); };
export const minDate = (a, b) => (a < b ? a : b);
export const maxDate = (a, b) => (a > b ? a : b);

// ───────────────────────── Fuseaux : heure murale ↔ instant (§6.4) ─────────────────────────
// Décalage (minutes) du fuseau `tz` à l'instant `t` : heure locale − UTC.
export function offsetAt(tz, t) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).formatToParts(t).map(x => [x.type, x.value]));
  return Math.round((Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second) - Math.floor(t / 1000) * 1000) / 60_000);
}
export function wallOf(t, tz) {
  const w = t + offsetAt(tz, t) * 60_000; const d = new Date(w);
  return { date: fromUTC(w), time: `${pad(d.getUTCHours())}:${pad(d.getUTCMinutes())}` };
}
// Convertit date + heure murale + fuseau IANA en instant(s). Ne dépend PAS du fuseau du processus.
// → { status:'ok', instants:[t] } | { status:'ambiguous', instants:[t1,t2] } | { status:'nonexistent', instants:[], suggestion:{date,time} }
export function resolveWallTime(date, time, tz) {
  const [hh, mm] = time.split(':').map(Number);
  const wall = toUTC(date) + (hh * 60 + mm) * 60_000;
  const offsets = new Set([-1, 0, 1].map(k => offsetAt(tz, wall + k * 86_400_000)));
  const instants = [...new Set([...offsets].map(o => wall - o * 60_000))]
    .filter(t => offsetAt(tz, t) === (wall - t) / 60_000).sort((a, b) => a - b);
  if (instants.length === 2) return { status: 'ambiguous', instants };
  if (instants.length === 1) return { status: 'ok', instants };
  // Heure inexistante : suggestion = l'heure décalée de l'ampleur du saut (ex. 02:30 → 03:30 à Paris).
  const before = offsetAt(tz, wall - 86_400_000);
  return { status: 'nonexistent', instants: [], suggestion: wallOf(wall - before * 60_000, tz) };
}

// ───────────────────────── Sommeil (§4.2, §6.2) ─────────────────────────
// input : { bed:{date,time}, wake:{date,time}, timeZone, bedChoice?, wakeChoice? } ; choice = 'earlier'|'later' pour une heure ambiguë.
export function buildSleepLog(input) {
  const pick = (r, choice, label) => {
    if (r.status === 'nonexistent') return { error: `${label} inexistante`, suggestion: r.suggestion };
    if (r.status === 'ambiguous') {
      if (!choice) return { needsChoice: label, instants: r.instants };
      return { t: choice === 'later' ? r.instants[1] : r.instants[0] };
    }
    return { t: r.instants[0] };
  };
  const b = pick(resolveWallTime(input.bed.date, input.bed.time, input.timeZone), input.bedChoice, 'heure de coucher');
  if (b.t === undefined) return { ok: false, ...b };
  const w = pick(resolveWallTime(input.wake.date, input.wake.time, input.timeZone), input.wakeChoice, 'heure de réveil');
  if (w.t === undefined) return { ok: false, ...w };
  const durationMin = (w.t - b.t) / 60_000;
  if (durationMin <= 0) return { ok: false, error: 'réveil avant le coucher' };
  if (durationMin > 20 * 60) return { ok: false, error: 'durée supérieure à 20 h' };
  return { ok: true, record: { bedtimeAt: new Date(b.t).toISOString(), wakeAt: new Date(w.t).toISOString(), timeZone: input.timeZone, date: wallOf(w.t, input.timeZone).date, durationMin } };
}

// ───────────────────────── Date logique (§6.1) ─────────────────────────
// À partir de l'heure murale locale (date + "HH:mm") : indépendant du fuseau du processus.
export const logicalDate = ({ date, time }, dayStartHour = 0) => (Number(time.slice(0, 2)) < dayStartHour ? addDays(date, -1) : date);

// ───────────────────────── Progression d'un objectif (§4.4) ─────────────────────────
export function metricProgress({ baseline, target }, current) {
  if (!Number.isFinite(baseline) || !Number.isFinite(target)) throw new Error('valeurs invalides');
  if (baseline === target) throw new Error('baseline = target interdit');
  if (current == null) return { raw: null, display: null, state: 'no-data' };
  const raw = (current - baseline) / (target - baseline);
  return { raw, display: Math.min(1, Math.max(0, raw)), state: raw > 1 ? 'beyond' : raw === 1 ? 'reached' : raw < 0 ? 'behind-start' : 'in-progress' };
}

// ───────────────────────── Habitudes : périodes, cibles, régularité, série (§4.8) ─────────────────────────
const achieved = (habit, log) => !!log && log.status === 'done' && (habit.target.kind === 'check' || log.value >= habit.target.amount);
const roundHalfUp = x => Math.floor(x + 0.5);
// habit : { startDate, archivedDate?, target:{kind,amount?}, schedule:[{from, frequency}] } ; logs : { [date]: {value,status} }
export function habitSegments(habit, logs, today, weekStartsOn = 1) {
  const versions = [...habit.schedule].sort((a, b) => (a.from < b.from ? -1 : 1));
  const segs = [];
  versions.forEach((v, i) => {
    const vStart = maxDate(v.from, habit.startDate);
    let vEnd = i + 1 < versions.length ? addDays(versions[i + 1].from, -1) : '9999-12-31';
    if (habit.archivedDate) vEnd = minDate(vEnd, habit.archivedDate);
    if (vStart > vEnd) return;
    const f = v.frequency;
    if (f.type === 'daily' || f.type === 'weekdays') {
      for (let d = vStart; d <= minDate(vEnd, today); d = addDays(d, 1)) {
        if (f.type === 'weekdays' && !f.days.includes(isoWeekday(d))) continue;
        const skipped = logs[d]?.status === 'skipped';
        segs.push({ start: d, end: d, target: skipped ? 0 : 1, done: achieved(habit, logs[d]) ? 1 : 0, closed: d < today });
      }
    } else {
      for (let p = f.type === 'perWeek' ? weekStart(vStart, weekStartsOn) : monthStart(vStart); p <= minDate(vEnd, today);) {
        const periodDays = f.type === 'perWeek' ? 7 : daysInMonth(p);
        const pEnd = addDays(p, periodDays - 1);
        const start = maxDate(p, vStart), end = minDate(pEnd, vEnd);
        let available = 0, done = 0;
        for (let d = start; d <= end; d = addDays(d, 1)) {
          if (logs[d]?.status !== 'skipped') available++;
          if (d <= today && achieved(habit, logs[d])) done++;
        }
        const target = Math.min(available, roundHalfUp((f.count * available) / periodDays));
        segs.push({ start, end, target, done, closed: end < today });
        p = addDays(pEnd, 1);
      }
    }
  });
  return segs;
}
export function habitStats(habit, logs, today, weekStartsOn = 1, windowDays = 30) {
  const segs = habitSegments(habit, logs, today, weekStartsOn);
  const counted = s => s.target > 0 && (s.closed || s.done >= s.target); // la période en cours ne compte que si elle est déjà réussie
  const windowStart = addDays(today, -(windowDays - 1));
  const inWin = segs.filter(s => counted(s) && s.end >= windowStart);
  const tgt = inWin.reduce((a, s) => a + s.target, 0);
  const rate = tgt === 0 ? null : inWin.reduce((a, s) => a + Math.min(s.done, s.target), 0) / tgt;
  let streak = 0;
  for (const s of [...segs].reverse()) {
    if (s.target === 0) continue;                    // période neutre (jours « off ») : ni gagnée ni perdue
    if (!s.closed && s.done < s.target) continue;    // période en cours pas encore réussie : en attente
    if (s.done >= s.target) streak++; else break;
  }
  let best = 0, run = 0;
  for (const s of segs) { if (s.target === 0 || (!s.closed && s.done < s.target)) continue; run = s.done >= s.target ? run + 1 : 0; best = Math.max(best, run); }
  const total = Object.entries(logs).filter(([d, l]) => d >= habit.startDate && d <= today && achieved(habit, l)).length;
  return { segments: segs, rate, streak, bestStreak: best, total };
}

// ───────────────────────── Unicité + suppression douce (§4.3) ─────────────────────────
// Simule un index unique IndexedDB/Dexie : l'unicité porte sur TOUTES les lignes, y compris supprimées.
export class Table {
  constructor(keyOf) { this.keyOf = keyOf; this.rows = new Map(); this.seq = 0; }
  byKey(k) { return [...this.rows.values()].find(r => this.keyOf(r) === k); }
  insert(r) { if (this.byKey(this.keyOf(r))) throw new Error('ConstraintError'); const row = { id: `id${++this.seq}`, deletedAt: null, deletionId: null, ...r }; this.rows.set(row.id, row); return row; }
  softDelete(id, deletionId, at) { Object.assign(this.rows.get(id), { deletedAt: at, deletionId }); }
  restore(deletionId) { for (const r of this.rows.values()) if (r.deletionId === deletionId) Object.assign(r, { deletedAt: null, deletionId: null }); }
  purge(id) { this.rows.delete(id); }
  active() { return [...this.rows.values()].filter(r => !r.deletedAt); }
}
// HabitLog : cocher/décocher réutilise la même ligne (décocher n'est pas une « suppression » visible).
export function toggleHabitLog(t, habitId, date, value, at) {
  const ex = t.byKey(`${habitId}|${date}`);
  if (!ex) return t.insert({ habitId, date, value, status: 'done' });
  if (ex.deletedAt) { Object.assign(ex, { deletedAt: null, deletionId: null, value, status: 'done' }); return ex; }
  t.softDelete(ex.id, null, at); return ex;
}
// Saisie unique par jour (poids, sommeil, bilan) : `choice` est OBLIGATOIRE si une ligne existe déjà.
//  - ligne active  : 'replace' (après confirmation, l'ancienne valeur est perdue) | 'cancel'
//  - ligne en corbeille : 'restore' (on récupère l'ancienne) | 'replace' (même ligne réutilisée, ancienne valeur perdue, sort de la corbeille)
export function upsertDaily(t, key, fields, choice) {
  const ex = t.byKey(key);
  if (!ex) return { action: 'created', row: t.insert(fields) };
  if (!choice) return { action: 'needs-choice', existing: { ...ex }, inTrash: !!ex.deletedAt };
  if (choice === 'cancel') return { action: 'cancelled', row: ex };
  if (choice === 'restore' && ex.deletedAt) { t.restore(ex.deletionId); return { action: 'restored', row: ex }; }
  if (choice === 'replace') { const previous = { ...ex }; Object.assign(ex, fields, { deletedAt: null, deletionId: null }); return { action: 'replaced', row: ex, previous }; }
  throw new Error('choix invalide');
}

// ───────────────────────── État de sauvegarde (§5) ─────────────────────────
export const initialBackupState = () => ({ lastGeneratedAt: null, lastConfirmedAt: null, confirmedVia: null, changesSinceConfirmed: 0, auto: { status: 'off', lastSuccessAt: null, lastError: null } });
export function backupReducer(s, ev) {
  switch (ev.type) {
    case 'change': return { ...s, changesSinceConfirmed: s.changesSinceConfirmed + 1 };
    case 'export-generated': return ev.verified ? { ...s, lastGeneratedAt: ev.at } : s;          // fichier produit et relu : PAS une preuve de conservation
    case 'user-confirmed-saved': return s.lastGeneratedAt ? { ...s, lastConfirmedAt: ev.at, confirmedVia: 'user', changesSinceConfirmed: 0 } : s;
    case 'auto-write': return ev.ok
      ? { ...s, lastConfirmedAt: ev.at, confirmedVia: 'auto-folder', changesSinceConfirmed: 0, auto: { status: 'ok', lastSuccessAt: ev.at, lastError: null } }
      : { ...s, auto: { ...s.auto, status: ev.error === 'permission-denied' || ev.error === 'permission-expired' ? 'needs-permission' : 'error', lastError: ev.error } };
    default: return s;
  }
}
export function backupReminderDue(s, nowMs, reminderDays = 7) {
  if (s.changesSinceConfirmed === 0) return false;
  if (!s.lastConfirmedAt) return true;
  return nowMs - Date.parse(s.lastConfirmedAt) > reminderDays * 86_400_000;
}
