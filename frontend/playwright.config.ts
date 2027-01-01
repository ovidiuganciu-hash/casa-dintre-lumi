import { defineConfig } from '@playwright/test';
const vp = (width: number, height: number, hasTouch = true) => ({ viewport: { width, height }, hasTouch, launchOptions: { args: ['--autoplay-policy=no-user-gesture-required'] } });
export default defineConfig({
  testDir: './tests', timeout: 90_000, fullyParallel: true, reporter: 'list',
  use: { baseURL: 'http://localhost:4173', trace: 'retain-on-failure' },
  webServer: { command: 'npm run preview', url: 'http://localhost:4173', reuseExistingServer: false },
  projects: [{ name: 'telefon', use: vp(390, 844) }, { name: 'tableta', use: vp(820, 1180) }, { name: 'desktop', use: vp(1280, 800, false) }],
});
