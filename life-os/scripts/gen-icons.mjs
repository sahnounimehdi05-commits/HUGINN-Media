// Génère les icônes PNG de la PWA à partir de public/icons/icon.svg (outil de dev, Playwright/Chromium).
// Usage : node scripts/gen-icons.mjs
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';

const svg = readFileSync('public/icons/icon.svg', 'utf8');
const targets = [
  { file: 'icon-192.png', size: 192, pad: 0 },
  { file: 'icon-512.png', size: 512, pad: 0 },
  { file: 'apple-touch-icon.png', size: 180, pad: 0 },
  // Icône « maskable » : contenu dans la zone sûre centrale (80 %), fond plein.
  { file: 'icon-maskable-512.png', size: 512, pad: 0.1, bg: '#F6F1E7' },
];
const browser = await chromium.launch();
for (const t of targets) {
  const page = await browser.newPage({ viewport: { width: t.size, height: t.size }, deviceScaleFactor: 1 });
  const inner = Math.round(t.size * (1 - 2 * t.pad));
  await page.setContent(`<html><body style="margin:0;background:${t.bg ?? 'transparent'};display:grid;place-items:center;width:${t.size}px;height:${t.size}px">
    <div style="width:${inner}px;height:${inner}px">${svg.replace('<svg ', '<svg width="100%" height="100%" ')}</div></body></html>`);
  await page.screenshot({ path: `public/icons/${t.file}`, omitBackground: !t.bg });
  await page.close();
}
await browser.close();
console.log('icônes générées');
