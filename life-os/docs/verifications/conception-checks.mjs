// Vérifications de cohérence de la conception LIFE OS (pas du code applicatif).
// Aucune dépendance. Lancer : node docs/verifications/conception-checks.mjs
// Les contrôles de dates se lancent dans plusieurs fuseaux via la variable TZ (voir run-checks.sh).
import assert from 'node:assert/strict';

const results = [];
const check = (name, fn) => { try { fn(); results.push(['OK', name]); } catch (e) { results.push(['ÉCHEC', name + ' — ' + e.message]); } };

// ── 1. Progression d'un objectif mesurable (règle §4.4 de CONCEPTION.md) ─────────
function metricProgress({ baseline, target }, current) {
  if (!Number.isFinite(baseline) || !Number.isFinite(target)) throw new Error('valeurs invalides');
  if (baseline === target) throw new Error('baseline = target interdit');
  if (current == null) return { raw: null, display: null, state: 'no-data' };
  const raw = (current - baseline) / (target - baseline);
  const display = Math.min(1, Math.max(0, raw));
  const state = raw >= 1 ? (raw > 1 ? 'beyond' : 'reached') : raw < 0 ? 'behind-start' : 'in-progress';
  return { raw, display, state };
}
const near = (a, b) => Math.abs(a - b) < 1e-9;
check('Objectif qui monte 0 → 10 km, mesure 6,5 → 65 %', () => assert.ok(near(metricProgress({ baseline: 0, target: 10 }, 6.5).raw, 0.65)));
check('Objectif qui descend 96 → 78 kg, mesure 90 → 33,3 %', () => assert.ok(near(metricProgress({ baseline: 96, target: 78 }, 90).raw, 1 / 3)));
check('Descente : 98 kg (au-dessus du départ) → affiché 0 %, état behind-start', () => { const r = metricProgress({ baseline: 96, target: 78 }, 98); assert.equal(r.display, 0); assert.equal(r.state, 'behind-start'); assert.ok(r.raw < 0); });
check('Descente : 76 kg (cible dépassée) → affiché 100 %, état beyond', () => { const r = metricProgress({ baseline: 96, target: 78 }, 76); assert.equal(r.display, 1); assert.equal(r.state, 'beyond'); });
check('Cible atteinte exactement → reached', () => assert.equal(metricProgress({ baseline: 96, target: 78 }, 78).state, 'reached'));
check('Aucune mesure → null (jamais 0 %)', () => { const r = metricProgress({ baseline: 96, target: 78 }, null); assert.equal(r.raw, null); assert.equal(r.display, null); });
check('baseline = target refusé', () => assert.throws(() => metricProgress({ baseline: 80, target: 80 }, 80)));
check('Changement de cible 78 → 82 : même mesure 90 → 42,9 %', () => assert.ok(near(metricProgress({ baseline: 96, target: 82 }, 90).raw, 6 / 14)));
check('Décimales : 95,9 → 0,1/18', () => assert.ok(near(metricProgress({ baseline: 96, target: 78 }, 95.9).raw, 0.1 / 18)));

// ── 2. Date logique (règle §4.2) ─────────────────────────────────────────────
const pad = n => String(n).padStart(2, '0');
const toLocalDate = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
// Date logique = date civile locale de l'instant, moins dayStartHour heures *d'horloge murale*.
function logicalDate(instant, dayStartHour) {
  const d = new Date(instant);
  if (d.getHours() < dayStartHour) { const y = new Date(d.getFullYear(), d.getMonth(), d.getDate() - 1, 12); return toLocalDate(y); }
  return toLocalDate(d);
}
// Arithmétique sur dates calendaires (jamais +86 400 000 ms).
function addDays(localDate, n) { const [y, m, d] = localDate.split('-').map(Number); return toLocalDate(new Date(y, m - 1, d + n, 12)); }

const TZ = process.env.TZ || 'local';
check(`[${TZ}] 02:00 avec début à 00h → même jour`, () => assert.equal(logicalDate(new Date(2026, 11, 22, 2, 0), 0), '2026-12-22'));
check(`[${TZ}] 02:00 avec début à 04h → veille`, () => assert.equal(logicalDate(new Date(2026, 11, 22, 2, 0), 4), '2026-12-21'));
check(`[${TZ}] 04:00 pile avec début à 04h → jour même`, () => assert.equal(logicalDate(new Date(2026, 11, 22, 4, 0), 4), '2026-12-22'));
check(`[${TZ}] 23:59:59 → 00:00:00 change la date (début 00h)`, () => { assert.equal(logicalDate(new Date(2026, 11, 21, 23, 59, 59), 0), '2026-12-21'); assert.equal(logicalDate(new Date(2026, 11, 22, 0, 0, 0), 0), '2026-12-22'); });
check(`[${TZ}] 1er janvier 01:00 avec début 04h → 31 décembre`, () => assert.equal(logicalDate(new Date(2027, 0, 1, 1, 0), 4), '2026-12-31'));
check(`[${TZ}] addDays traverse le passage à l'heure d'été (28/03/2027)`, () => { assert.equal(addDays('2027-03-27', 1), '2027-03-28'); assert.equal(addDays('2027-03-28', 1), '2027-03-29'); });
check(`[${TZ}] addDays traverse le passage à l'heure d'hiver (31/10/2027)`, () => assert.equal(addDays('2027-10-30', 2), '2027-11-01'));
check(`[${TZ}] année bissextile : 28/02/2028 + 1 = 29/02`, () => assert.equal(addDays('2028-02-28', 1), '2028-02-29'));
check(`[${TZ}] 7 × addDays(1) depuis un lundi = lundi suivant, même en mars`, () => { let d = '2027-03-22'; for (let i = 0; i < 7; i++) d = addDays(d, 1); assert.equal(d, '2027-03-29'); });

// Durée de sommeil calculée sur les instants réels (fuseau de l'appareil).
const hours = (a, b) => (b - a) / 3_600_000;
if (TZ === 'Europe/Paris') {
  check('[Europe/Paris] nuit 23:00 → 07:00 au passage à l\'heure d\'été = 7 h', () => assert.equal(hours(new Date(2027, 2, 27, 23), new Date(2027, 2, 28, 7)), 7));
  check('[Europe/Paris] nuit 23:00 → 07:00 au passage à l\'heure d\'hiver = 9 h', () => assert.equal(hours(new Date(2027, 9, 30, 23), new Date(2027, 9, 31, 7)), 9));
  check('[Europe/Paris] nuit normale 23:00 → 07:00 = 8 h', () => assert.equal(hours(new Date(2027, 0, 9, 23), new Date(2027, 0, 10, 7)), 8));
  check('[Europe/Paris] heure inexistante 02:30 le 28/03/2027 est décalée par le moteur (→ 03:30)', () => assert.equal(new Date(2027, 2, 28, 2, 30).getHours(), 3));
}
// Voyage : un instant unique donne des dates logiques différentes selon le fuseau de l'appareil.
check('Voyage : 21/12/2026 23:30 à Paris = 21/12 à Paris, 21/12 17:30 à New York, 22/12 à Tokyo', () => {
  const instant = Date.UTC(2026, 11, 21, 22, 30);
  const fmt = tz => new Intl.DateTimeFormat('en-CA', { timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit' }).format(instant);
  assert.equal(fmt('Europe/Paris'), '2026-12-21'); assert.equal(fmt('America/New_York'), '2026-12-21'); assert.equal(fmt('Asia/Tokyo'), '2026-12-22');
});

// ── 3. Contrastes WCAG des jetons de couleur (§9) ───────────────────────────
const lum = h => { const c = [0, 2, 4].map(i => parseInt(h.slice(1 + i, 3 + i), 16) / 255).map(x => x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
const pairs = [
  ['jour ink/bg', '#3B3129', '#F6F1E7'], ['jour ink-soft/bg', '#6F6254', '#F6F1E7'], ['jour ink-soft/sunken', '#6F6254', '#EEE7DA'], ['jour ink-soft/surface', '#6F6254', '#FCFAF5'],
  ['jour sage/bg', '#5A6E50', '#F6F1E7'], ['jour surface/sage (bouton)', '#FCFAF5', '#5A6E50'], ['jour sage-deep/sage-soft', '#4D6044', '#DDE4D5'],
  ['jour clay/bg', '#9A5240', '#F6F1E7'], ['jour honey/bg', '#86693F', '#F6F1E7'],
  ['soir ink/bg', '#ECE5D8', '#23211D'], ['soir ink-soft/bg', '#ADA393', '#23211D'], ['soir ink-soft/surface', '#ADA393', '#2B2924'],
  ['soir sage/bg', '#A3B596', '#23211D'], ['soir sage-deep/sage-soft', '#B7C7AA', '#38402F'], ['soir bg/sage (bouton)', '#23211D', '#A3B596'], ['soir clay/bg', '#D99A86', '#23211D'], ['soir honey/bg', '#D2B27C', '#23211D'],
];
for (const [n, f, b] of pairs) check(`Contraste ${n} ≥ 4,5 (${ratio(f, b).toFixed(2)})`, () => assert.ok(ratio(f, b) >= 4.5));
// Éléments d'interface non textuels (bord d'une case vide, barre de progression) : WCAG 1.4.11 exige ≥ 3:1.
const uiPairs = [['jour sage-mid/bg', '#768A6B', '#F6F1E7'], ['jour sage-mid/sunken', '#768A6B', '#EEE7DA'], ['soir sage-mid/bg', '#7F906F', '#23211D'], ['soir sage-mid/surface', '#7F906F', '#2B2924']];
for (const [n, f, b] of uiPairs) check(`Contraste UI ${n} ≥ 3 (${ratio(f, b).toFixed(2)})`, () => assert.ok(ratio(f, b) >= 3));

for (const [s, n] of results) console.log(`${s.padEnd(5)} ${n}`);
const failed = results.filter(r => r[0] !== 'OK').length;
console.log(`\n${results.length - failed}/${results.length} contrôles OK`);
process.exitCode = failed ? 1 : 0;
