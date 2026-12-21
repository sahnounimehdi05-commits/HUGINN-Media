// Contrôles des RÈGLES DE CONCEPTION de LIFE OS (pas des tests applicatifs : l'application n'existe pas).
// Ils exécutent les implémentations de référence de rules.mjs. Aucune dépendance.
// Lancer : ./run-checks.sh (répète l'exécution dans 4 fuseaux pour prouver l'indépendance au fuseau du processus).
import assert from 'node:assert/strict';
import {
  addDays, isoWeekday, weekStart, resolveWallTime, wallOf, buildSleepLog, logicalDate, metricProgress,
  habitSegments, habitStats, Table, toggleHabitLog, upsertDaily, initialBackupState, backupReducer, backupReminderDue,
} from './rules.mjs';

const results = [];
const TZ = process.env.TZ || 'local';
const check = (group, name, fn) => { try { fn(); results.push(['OK', group, name]); } catch (e) { results.push(['ÉCHEC', group, `${name} — ${e.message.split('\n')[0]}`]); } };
const near = (a, b) => Math.abs(a - b) < 1e-9;
const iso = t => new Date(t).toISOString();

// ── G1. Progression d'un objectif (§4.4) ──
const G = 'objectifs';
check(G, 'monte 0 → 10 km, mesure 6,5 → 65 %', () => assert.ok(near(metricProgress({ baseline: 0, target: 10 }, 6.5).raw, 0.65)));
check(G, 'descend 96 → 78 kg, mesure 90 → 1/3', () => assert.ok(near(metricProgress({ baseline: 96, target: 78 }, 90).raw, 1 / 3)));
check(G, 'descente, 98 kg : affiché 0 %, état behind-start', () => { const r = metricProgress({ baseline: 96, target: 78 }, 98); assert.equal(r.display, 0); assert.equal(r.state, 'behind-start'); });
check(G, 'descente, 76 kg : affiché 100 %, état beyond', () => { const r = metricProgress({ baseline: 96, target: 78 }, 76); assert.equal(r.display, 1); assert.equal(r.state, 'beyond'); });
check(G, 'cible atteinte exactement → reached', () => assert.equal(metricProgress({ baseline: 96, target: 78 }, 78).state, 'reached'));
check(G, 'aucune mesure → null, jamais 0 %', () => assert.equal(metricProgress({ baseline: 96, target: 78 }, null).display, null));
check(G, 'baseline = target refusé', () => assert.throws(() => metricProgress({ baseline: 80, target: 80 }, 80)));
check(G, 'cible modifiée 78 → 82, mesure 90 → 6/14', () => assert.ok(near(metricProgress({ baseline: 96, target: 82 }, 90).raw, 6 / 14)));

// ── G2. Date logique et arithmétique calendaire (§6.1, §6.4) ──
const D = 'dates';
check(D, '01:59 avec début 00h → même jour', () => assert.equal(logicalDate({ date: '2026-12-22', time: '01:59' }, 0), '2026-12-22'));
check(D, '01:59 avec début 02h → veille', () => assert.equal(logicalDate({ date: '2026-12-22', time: '01:59' }, 2), '2026-12-21'));
check(D, '02:00 avec début 02h → jour même', () => assert.equal(logicalDate({ date: '2026-12-22', time: '02:00' }, 2), '2026-12-22'));
check(D, '02:00 avec début 04h → veille', () => assert.equal(logicalDate({ date: '2026-12-22', time: '02:00' }, 4), '2026-12-21'));
check(D, '23:59 → 00:00 (début 00h) change la date', () => { assert.equal(logicalDate({ date: '2026-12-21', time: '23:59' }, 0), '2026-12-21'); assert.equal(logicalDate({ date: '2026-12-22', time: '00:00' }, 0), '2026-12-22'); });
check(D, '01/01 01:00 avec début 04h → 31/12', () => assert.equal(logicalDate({ date: '2027-01-01', time: '01:00' }, 4), '2026-12-31'));
check(D, 'addDays traverse les changements d\'heure 2027', () => { assert.equal(addDays('2027-03-27', 2), '2027-03-29'); assert.equal(addDays('2027-10-30', 2), '2027-11-01'); });
check(D, '29/02/2028 existe, 2027 non bissextile', () => { assert.equal(addDays('2028-02-28', 1), '2028-02-29'); assert.equal(addDays('2027-02-28', 1), '2027-03-01'); });
check(D, 'début de semaine lundi / dimanche', () => { assert.equal(weekStart('2027-01-10', 1), '2027-01-04'); assert.equal(weekStart('2027-01-10', 7), '2027-01-10'); assert.equal(isoWeekday('2027-01-10'), 7); });

// ── G3. Heures murales ambiguës / inexistantes (§6.4) — conversion explicite, indépendante du fuseau du processus ──
const Z = 'fuseaux';
check(Z, 'Paris 28/03/2027 02:30 inexistante → suggestion 03:30', () => { const r = resolveWallTime('2027-03-28', '02:30', 'Europe/Paris'); assert.equal(r.status, 'nonexistent'); assert.deepEqual(r.suggestion, { date: '2027-03-28', time: '03:30' }); });
check(Z, 'Paris 31/10/2027 02:30 ambiguë → 00:30Z puis 01:30Z', () => { const r = resolveWallTime('2027-10-31', '02:30', 'Europe/Paris'); assert.equal(r.status, 'ambiguous'); assert.deepEqual(r.instants.map(iso), ['2027-10-31T00:30:00.000Z', '2027-10-31T01:30:00.000Z']); });
check(Z, 'Paris 31/10/2027 03:30 non ambiguë', () => assert.equal(resolveWallTime('2027-10-31', '03:30', 'Europe/Paris').status, 'ok'));
check(Z, 'New York 14/03/2027 02:30 inexistante ; 07/11/2027 01:30 ambiguë', () => { assert.equal(resolveWallTime('2027-03-14', '02:30', 'America/New_York').status, 'nonexistent'); assert.equal(resolveWallTime('2027-11-07', '01:30', 'America/New_York').status, 'ambiguous'); });
check(Z, 'Auckland (hémisphère sud) 26/09/2027 02:30 inexistante ; 04/04/2027 02:30 ambiguë', () => { assert.equal(resolveWallTime('2027-09-26', '02:30', 'Pacific/Auckland').status, 'nonexistent'); assert.equal(resolveWallTime('2027-04-04', '02:30', 'Pacific/Auckland').status, 'ambiguous'); });
check(Z, 'aller-retour instant → heure murale', () => { const [t] = resolveWallTime('2026-12-21', '23:30', 'Europe/Paris').instants; assert.deepEqual(wallOf(t, 'Europe/Paris'), { date: '2026-12-21', time: '23:30' }); });

// ── G4. Sommeil stocké en instants (§4.2) ──
const S = 'sommeil';
const sleep = (bd, bt, wd, wt, tz = 'Europe/Paris', extra = {}) => buildSleepLog({ bed: { date: bd, time: bt }, wake: { date: wd, time: wt }, timeZone: tz, ...extra });
check(S, 'nuit normale 23:00 → 07:00 = 480 min', () => assert.equal(sleep('2027-01-09', '23:00', '2027-01-10', '07:00').record.durationMin, 480));
check(S, 'passage heure d\'été 23:00 → 07:00 = 420 min', () => assert.equal(sleep('2027-03-27', '23:00', '2027-03-28', '07:00').record.durationMin, 420));
check(S, 'passage heure d\'hiver 23:00 → 07:00 = 540 min', () => assert.equal(sleep('2027-10-30', '23:00', '2027-10-31', '07:00').record.durationMin, 540));
check(S, 'coucher 02:30 ambigu sans choix → demande de précision', () => assert.equal(sleep('2027-10-31', '02:30', '2027-10-31', '07:00').needsChoice, 'heure de coucher'));
check(S, 'coucher 02:30 ambigu, 1re occurrence → 330 min ; 2de → 270 min', () => { assert.equal(sleep('2027-10-31', '02:30', '2027-10-31', '07:00', 'Europe/Paris', { bedChoice: 'earlier' }).record.durationMin, 330); assert.equal(sleep('2027-10-31', '02:30', '2027-10-31', '07:00', 'Europe/Paris', { bedChoice: 'later' }).record.durationMin, 270); });
check(S, 'coucher 02:30 inexistant → refus avec suggestion 03:30', () => { const r = sleep('2027-03-28', '02:30', '2027-03-28', '08:00'); assert.equal(r.ok, false); assert.equal(r.suggestion.time, '03:30'); });
check(S, 'stocke des instants ISO UTC + date = date civile du réveil', () => { const r = sleep('2027-01-09', '23:00', '2027-01-10', '07:00').record; assert.equal(r.bedtimeAt, '2027-01-09T22:00:00.000Z'); assert.equal(r.wakeAt, '2027-01-10T06:00:00.000Z'); assert.equal(r.date, '2027-01-10'); });
check(S, 'réveil avant coucher refusé ; > 20 h refusé', () => { assert.equal(sleep('2027-01-10', '07:00', '2027-01-10', '06:00').ok, false); assert.equal(sleep('2027-01-09', '08:00', '2027-01-10', '07:00').ok, false); });
check(S, 'modification de saisie → durée recalculée depuis les instants', () => { const a = sleep('2027-01-09', '23:00', '2027-01-10', '07:00').record.durationMin; const b = sleep('2027-01-09', '23:30', '2027-01-10', '07:00').record.durationMin; assert.equal(a - b, 30); });

// ── G5. Voyage (§6.5) ──
const V = 'voyage';
check(V, 'Los Angeles → Auckland : le 22/12 est sauté', () => {
  const dep = resolveWallTime('2026-12-21', '22:00', 'America/Los_Angeles').instants[0];
  const arr = dep + 13 * 3_600_000; assert.equal(wallOf(arr, 'Pacific/Auckland').date, '2026-12-23');
});
check(V, 'Auckland → Los Angeles : le 23/12 est vécu deux fois', () => {
  const dep = resolveWallTime('2026-12-23', '19:00', 'Pacific/Auckland').instants[0];
  const arr = dep + 12 * 3_600_000; assert.equal(wallOf(arr, 'America/Los_Angeles').date, '2026-12-23');
});
check(V, 'jour vécu deux fois : la 2de « journée du 23 » retrouve l\'habitude déjà cochée (même clé LocalDate, aucune ligne en plus)', () => {
  const t = new Table(r => `${r.habitId}|${r.date}`); toggleHabitLog(t, 'h', '2026-12-23', 1, 'x');
  // Après le vol, « aujourd'hui » vaut encore 2026-12-23 : l'app lit la même ligne, rien n'est déplacé ni dupliqué.
  const row = t.byKey('h|2026-12-23'); assert.equal(row.deletedAt, null); assert.equal(t.rows.size, 1);
});

// ── G6. Fréquences d'habitudes (§4.8) ──
const H = 'habitudes';
const done = (...ds) => Object.fromEntries(ds.map(d => [d, { value: 1, status: 'done' }]));
const off = (...ds) => Object.fromEntries(ds.map(d => [d, { value: 0, status: 'skipped' }]));
const daily = { startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency: { type: 'daily' } }] };
check(H, 'quotidienne : jour off neutre, jour en cours non compté → 100 %, série 5', () => {
  const s = habitStats(daily, { ...done('2027-01-04', '2027-01-05', '2027-01-07', '2027-01-08', '2027-01-09'), ...off('2027-01-06') }, '2027-01-10');
  assert.equal(s.rate, 1); assert.equal(s.streak, 5); assert.equal(s.total, 5);
});
check(H, 'quotidienne : un jour manqué casse la série, pas le total ni la meilleure série', () => {
  const s = habitStats(daily, done('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-08'), '2027-01-09');
  assert.equal(s.streak, 1); assert.equal(s.bestStreak, 3); assert.equal(s.total, 4); assert.ok(near(s.rate, 4 / 5));
});
const perWeek = (startDate, count = 3) => ({ startDate, target: { kind: 'check' }, schedule: [{ from: startDate, frequency: { type: 'perWeek', count } }] });
check(H, '3×/semaine créée un jeudi : cible de la 1re semaine = arrondi(3×4/7) = 2', () => assert.equal(habitSegments(perWeek('2027-01-07'), {}, '2027-01-10')[0].target, 2));
check(H, '3×/semaine avec 1 jour off → cible 3 ; avec 4 jours off → cible 1', () => {
  assert.equal(habitSegments(perWeek('2027-01-04'), off('2027-01-06'), '2027-01-17')[0].target, 3);
  assert.equal(habitSegments(perWeek('2027-01-04'), off('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-07'), '2027-01-17')[0].target, 1);
});
check(H, '3×/semaine, semaine entière off → neutre, la série continue', () => {
  const logs = { ...done('2027-01-04', '2027-01-05', '2027-01-06'), ...off('2027-01-11', '2027-01-12', '2027-01-13', '2027-01-14', '2027-01-15', '2027-01-16', '2027-01-17'), ...done('2027-01-18', '2027-01-19', '2027-01-20') };
  const s = habitStats(perWeek('2027-01-04'), logs, '2027-01-25'); assert.equal(s.segments[1].target, 0); assert.equal(s.streak, 2);
});
check(H, 'semaine en cours pas encore réussie : ni comptée ni bloquante', () => {
  const s = habitStats(perWeek('2027-01-04'), done('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-11'), '2027-01-12');
  assert.equal(s.streak, 1); assert.equal(s.rate, 1);
});
check(H, 'changement 3×/semaine → quotidienne un mercredi : segment lun–mar cible 1, puis 1/jour', () => {
  const h = { startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency: { type: 'perWeek', count: 3 } }, { from: '2027-01-13', frequency: { type: 'daily' } }] };
  const segs = habitSegments(h, {}, '2027-01-17'); const split = segs.find(s => s.start === '2027-01-11');
  assert.deepEqual([split.end, split.target], ['2027-01-12', 1]); assert.equal(segs.filter(s => s.start >= '2027-01-13').length, 5);
});
check(H, 'quantité 8 verres, 6 saisis → non atteint (partiel)', () => {
  const h = { ...daily, target: { kind: 'quantity', amount: 8 } };
  assert.equal(habitSegments(h, { '2027-01-04': { value: 6, status: 'done' } }, '2027-01-05')[0].done, 0);
  assert.equal(habitSegments(h, { '2027-01-04': { value: 8, status: 'done' } }, '2027-01-05')[0].done, 1);
});
check(H, 'jours précis lun/mer/ven, fait un mardi → total +1, régularité inchangée', () => {
  const h = { startDate: '2027-01-04', target: { kind: 'check' }, schedule: [{ from: '2027-01-04', frequency: { type: 'weekdays', days: [1, 3, 5] } }] };
  const s = habitStats(h, done('2027-01-04', '2027-01-05', '2027-01-06', '2027-01-08'), '2027-01-09');
  assert.equal(s.total, 4); assert.equal(s.rate, 1); assert.equal(s.segments.length, 3);
});
check(H, '10×/mois créée le 15/02/2027 : cible = arrondi(10×14/28) = 5', () => {
  const h = { startDate: '2027-02-15', target: { kind: 'check' }, schedule: [{ from: '2027-02-15', frequency: { type: 'perMonth', count: 10 } }] };
  assert.equal(habitSegments(h, {}, '2027-02-20')[0].target, 5);
});
check(H, 'habitude archivée : aucune période après l\'archivage', () => {
  const s = habitSegments({ ...daily, archivedDate: '2027-01-06' }, {}, '2027-01-20'); assert.equal(s.at(-1).end, '2027-01-06');
});

// ── G7. Unicité + suppression douce (§4.3) — simulation d'un index unique qui inclut les lignes supprimées ──
const U = 'unicité';
check(U, 'HabitLog cocher/décocher/recocher → une seule ligne, même id', () => {
  const t = new Table(r => `${r.habitId}|${r.date}`); const a = toggleHabitLog(t, 'h', '2027-01-04', 1, 'x');
  toggleHabitLog(t, 'h', '2027-01-04', 1, 'y'); assert.ok(t.byKey('h|2027-01-04').deletedAt);
  const c = toggleHabitLog(t, 'h', '2027-01-04', 1, 'z'); assert.equal(c.id, a.id); assert.equal(c.deletedAt, null); assert.equal(t.rows.size, 1);
});
check(U, 'insertion directe d\'un doublon (même supprimé) → ConstraintError', () => {
  const t = new Table(r => r.date); const r = t.insert({ date: '2027-01-04', value: 82 }); t.softDelete(r.id, 'd1', 'x');
  assert.throws(() => t.insert({ date: '2027-01-04', value: 81 }), /ConstraintError/);
});
check(U, 'poids existant actif : sans choix → demande ; remplacer → même ligne, ancienne valeur rendue pour l\'annonce', () => {
  const t = new Table(r => r.date); upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 82.4 });
  assert.equal(upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 82.1 }).action, 'needs-choice');
  const r = upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 82.1 }, 'replace'); assert.equal(r.previous.value, 82.4); assert.equal(r.row.value, 82.1); assert.equal(t.rows.size, 1);
});
check(U, 'poids du jour en corbeille + nouvelle saisie : restaurer → ancienne valeur', () => {
  const t = new Table(r => r.date); const { row } = upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 82.4 }); t.softDelete(row.id, 'd1', 'x');
  const n = upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 81 }); assert.equal(n.inTrash, true);
  const r = upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 81 }, 'restore'); assert.equal(r.row.value, 82.4); assert.equal(r.row.deletedAt, null);
});
check(U, 'poids du jour en corbeille + nouvelle saisie : remplacer → sort de la corbeille avec la nouvelle valeur', () => {
  const t = new Table(r => r.date); const { row } = upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 82.4 }); t.softDelete(row.id, 'd1', 'x');
  const r = upsertDaily(t, '2027-01-04', { date: '2027-01-04', value: 81 }, 'replace'); assert.equal(r.row.value, 81); assert.equal(r.row.deletedAt, null); assert.equal(t.active().length, 1);
});
check(U, 'après purge, une nouvelle saisie crée une nouvelle ligne (nouvel id)', () => {
  const t = new Table(r => r.weekStart); const { row } = upsertDaily(t, '2027-01-04', { weekStart: '2027-01-04', wins: 'a' }); t.softDelete(row.id, 'd1', 'x'); t.purge(row.id);
  const r = upsertDaily(t, '2027-01-04', { weekStart: '2027-01-04', wins: 'b' }); assert.equal(r.action, 'created'); assert.notEqual(r.row.id, row.id);
});
check(U, 'restauration par deletionId : parent + enfants supprimés ensemble ; enfant supprimé avant reste supprimé', () => {
  const t = new Table(r => r.k); const p = t.insert({ k: 'goal' }), c1 = t.insert({ k: 'm1' }), c2 = t.insert({ k: 'm2' });
  t.softDelete(c2.id, 'early', 'x'); t.softDelete(p.id, 'op', 'y'); t.softDelete(c1.id, 'op', 'y'); t.restore('op');
  assert.equal(p.deletedAt, null); assert.equal(c1.deletedAt, null); assert.ok(c2.deletedAt);
});

// ── G8. État de sauvegarde (§5) ──
const B = 'sauvegarde';
const run = (...evs) => evs.reduce(backupReducer, initialBackupState());
check(B, 'fichier généré et vérifié ≠ sauvegarde confirmée', () => { const s = run({ type: 'change' }, { type: 'export-generated', verified: true, at: '2027-01-04T10:00:00Z' }); assert.ok(s.lastGeneratedAt); assert.equal(s.lastConfirmedAt, null); assert.equal(backupReminderDue(s, Date.parse('2027-01-04T11:00:00Z')), true); });
check(B, 'export non vérifié → rien n\'est mis à jour', () => assert.equal(run({ type: 'export-generated', verified: false, at: 'x' }).lastGeneratedAt, null));
check(B, 'confirmation utilisateur → confirmée, compteur remis à 0', () => { const s = run({ type: 'change' }, { type: 'export-generated', verified: true, at: 'a' }, { type: 'user-confirmed-saved', at: '2027-01-04T10:00:00Z' }); assert.equal(s.confirmedVia, 'user'); assert.equal(s.changesSinceConfirmed, 0); });
check(B, 'confirmation sans fichier généré → ignorée', () => assert.equal(run({ type: 'user-confirmed-saved', at: 'a' }).lastConfirmedAt, null));
check(B, 'auto : autorisation refusée → needs-permission, date confirmée inchangée', () => { const s = run({ type: 'auto-write', ok: true, at: '2027-01-04T10:00:00Z' }, { type: 'change' }, { type: 'auto-write', ok: false, error: 'permission-denied' }); assert.equal(s.auto.status, 'needs-permission'); assert.equal(s.lastConfirmedAt, '2027-01-04T10:00:00Z'); assert.equal(s.changesSinceConfirmed, 1); });
check(B, 'auto : autorisation expirée → needs-permission', () => assert.equal(run({ type: 'auto-write', ok: false, error: 'permission-expired' }).auto.status, 'needs-permission'));
check(B, 'auto : écriture interrompue → error, rien de confirmé', () => { const s = run({ type: 'auto-write', ok: false, error: 'write-interrupted' }); assert.equal(s.auto.status, 'error'); assert.equal(s.lastConfirmedAt, null); });
check(B, 'rappel : aucun si aucune modification ; oui après 7 jours + modifications', () => {
  const s = run({ type: 'export-generated', verified: true, at: 'a' }, { type: 'user-confirmed-saved', at: '2027-01-01T00:00:00Z' });
  assert.equal(backupReminderDue(s, Date.parse('2027-02-01T00:00:00Z')), false);
  assert.equal(backupReminderDue(backupReducer(s, { type: 'change' }), Date.parse('2027-01-09T00:00:00Z')), true);
  assert.equal(backupReminderDue(backupReducer(s, { type: 'change' }), Date.parse('2027-01-05T00:00:00Z')), false);
});

// ── G9. Contrastes WCAG (§9.2) ──
const C = 'contrastes';
const lum = h => { const c = [0, 2, 4].map(i => parseInt(h.slice(1 + i, 3 + i), 16) / 255).map(x => x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
const textPairs = [
  ['jour ink/bg', '#3B3129', '#F6F1E7'], ['jour ink-soft/bg', '#6F6254', '#F6F1E7'], ['jour ink-soft/sunken', '#6F6254', '#EEE7DA'], ['jour ink-soft/surface', '#6F6254', '#FCFAF5'],
  ['jour sage/bg', '#5A6E50', '#F6F1E7'], ['jour surface/sage (bouton)', '#FCFAF5', '#5A6E50'], ['jour sage-deep/sage-soft', '#4D6044', '#DDE4D5'],
  ['jour clay/bg', '#9A5240', '#F6F1E7'], ['jour honey/bg', '#86693F', '#F6F1E7'],
  ['soir ink/bg', '#ECE5D8', '#23211D'], ['soir ink-soft/bg', '#ADA393', '#23211D'], ['soir ink-soft/surface', '#ADA393', '#2B2924'],
  ['soir sage/bg', '#A3B596', '#23211D'], ['soir sage-deep/sage-soft', '#B7C7AA', '#38402F'], ['soir bg/sage (bouton)', '#23211D', '#A3B596'], ['soir clay/bg', '#D99A86', '#23211D'], ['soir honey/bg', '#D2B27C', '#23211D'],
];
for (const [n, f, b] of textPairs) check(C, `texte ${n} ≥ 4,5 (${ratio(f, b).toFixed(2)})`, () => assert.ok(ratio(f, b) >= 4.5));
const uiPairs = [['jour sage-mid/bg', '#768A6B', '#F6F1E7'], ['jour sage-mid/sunken', '#768A6B', '#EEE7DA'], ['soir sage-mid/bg', '#7F906F', '#23211D'], ['soir sage-mid/surface', '#7F906F', '#2B2924']];
for (const [n, f, b] of uiPairs) check(C, `interface ${n} ≥ 3 (${ratio(f, b).toFixed(2)})`, () => assert.ok(ratio(f, b) >= 3));

// ── Rapport ──
const groups = [...new Set(results.map(r => r[1]))];
for (const g of groups) { const rs = results.filter(r => r[1] === g); console.log(`[${g}] ${rs.filter(r => r[0] === 'OK').length}/${rs.length}`); }
for (const [s, g, n] of results) if (s !== 'OK' || process.env.VERBOSE) console.log(`  ${s.padEnd(5)} [${g}] ${n}`);
const failed = results.filter(r => r[0] !== 'OK').length;
console.log(`TZ=${TZ} : ${results.length - failed}/${results.length} contrôles OK`);
process.exitCode = failed ? 1 : 0;
