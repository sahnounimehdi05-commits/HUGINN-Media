// Génère src/styles/fonts.css à partir des CSS officiels de Fontsource, en ne gardant que
// les sous-ensembles latin et latin-ext (budget de polices, CONCEPTION.md §9.3).
// Usage : node scripts/gen-fonts-css.mjs
import { readFileSync, writeFileSync } from 'node:fs';

const sources = [
  { family: 'Fraunces', css: 'node_modules/@fontsource-variable/fraunces/soft.css', dir: '../../node_modules/@fontsource-variable/fraunces/files/' },
  { family: 'Figtree', css: 'node_modules/@fontsource-variable/figtree/wght.css', dir: '../../node_modules/@fontsource-variable/figtree/files/' },
];
let out = `/*
 * FICHIER GÉNÉRÉ par scripts/gen-fonts-css.mjs — ne pas modifier à la main.
 * Polices AUTO-HÉBERGÉES (licence OFL) : embarquées dans la build, mises en cache par le Service Worker,
 * aucune requête vers un serveur externe (CONCEPTION.md §9.3, CSP font-src 'self').
 * Sous-ensembles latin + latin-ext uniquement (français complet).
 */
`;
for (const s of sources) {
  const blocks = readFileSync(s.css, 'utf8').match(/@font-face\s*{[^}]+}/g) ?? [];
  const kept = blocks.filter(b => /-(latin|latin-ext)-[a-z]+-normal\.woff2/.test(b));
  if (kept.length !== 2) throw new Error(`${s.family}: ${kept.length} blocs trouvés au lieu de 2`);
  for (const b of kept) {
    out += b
      .replace(/font-family: '[^']+';/, `font-family: '${s.family}';`)
      .replace(/url\(\.\/files\//, `url('${s.dir}`)
      .replace(/\.woff2\)/, ".woff2')") + '\n';
  }
}
writeFileSync('src/styles/fonts.css', out);
console.log('src/styles/fonts.css généré');
