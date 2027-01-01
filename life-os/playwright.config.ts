import { defineConfig, devices } from '@playwright/test';

/** Tests de bout en bout sur le BUILD de production (Service Worker et CSP réels). */
export default defineConfig({
  testDir: 'tests/e2e',
  timeout: 30_000,
  fullyParallel: false,
  workers: 1,
  reporter: [['list']],
  use: { baseURL: 'http://127.0.0.1:4173/', trace: 'off', locale: 'fr-FR', timezoneId: 'Europe/Paris' },
  webServer: [
    { command: 'npm run build && npx vite preview --port 4173 --strictPort --host 127.0.0.1', url: 'http://127.0.0.1:4173/', reuseExistingServer: false, timeout: 120_000 },
    // Serveur de développement : permet d'importer les modules TypeScript dans le vrai navigateur (tests de l'API fichiers).
    { command: 'npx vite --port 5174 --strictPort --host 127.0.0.1', url: 'http://127.0.0.1:5174/', reuseExistingServer: false, timeout: 60_000 },
  ],
  projects: [
    { name: 'desktop', testIgnore: /chrome-fs/, use: { ...devices['Desktop Chrome'] } },
    { name: 'mobile', testIgnore: /chrome-fs/, use: { ...devices['Pixel 7'] } },
    { name: 'chrome-fs', testMatch: /chrome-fs/, use: { ...devices['Desktop Chrome'], baseURL: 'http://127.0.0.1:5174/' } },
  ],
});
