import { test, expect } from '@playwright/test'; import { M, next, open, overflow, solve, stage, start } from './play'; import { existsSync } from 'node:fs'; import { fileURLToPath } from 'node:url';
const yes3 = async (p: any) => { for (const n of ['Ioana', 'Al doilea da', 'Al treilea da']) await p.getByRole('button', { name: n }).click(); };
test.beforeEach(({ page }) => { page.on('pageerror', e => { throw e; }); });

test('whole adventure, named Echo, ending "acasă"', async ({ page }, info) => {
  const shot = (n: string) => process.env.SHOTS ? page.screenshot({ path: `${process.env.SHOTS}/${info.project.name}-${n}.png` }) : null;
  await page.goto('./'); await shot('1'); await start(page); await shot('2');
  for (const id of ['m1', 'm2', 'm3']) { await solve(page, id); await overflow(page); if (id === 'm1') await shot('3'); }
  await expect(page.getByRole('tab')).toHaveCount(2); await shot('4'); await solve(page, 'm4'); await solve(page, 'm5');
  await expect(page.getByRole('tab')).toHaveCount(2); await solve(page, 'm7'); await solve(page, 'm6'); await solve(page, 'm8');
  await page.getByRole('button', { name: 'Te auzim' }).click(); await next(page); await solve(page, 'm9');
  await page.getByLabel('Răspunsul vostru').fill('dați-mi un nume'); await page.getByRole('button', { name: 'Spuneți-i casei' }).click(); await page.getByLabel('Numele', { exact: true }).fill('Tudor'); await page.getByRole('button', { name: 'Așa îl cheamă' }).click();
  await page.getByRole('button', { name: 'Camera se întoarce acasă' }).click(); await shot('5'); await yes3(page);
  await expect(page.getByRole('heading', { name: 'Camera de acasă' })).toBeVisible(); await expect(page.getByText('Tudor a tăcut')).toBeVisible(); await expect(page.locator('.cert')).toContainText('Familia Ștefănescu'); await expect(page.locator('.cert')).toContainText('9 din 9'); await overflow(page); await shot('6');
  await page.reload(); await page.getByRole('button', { name: 'Revedeți finalul' }).click(); await expect(page.getByRole('heading', { name: 'Camera de acasă' })).toBeVisible();
});
test('other branch order, skipped discovery, ending "drum", restart', async ({ page }) => {
  await start(page); for (const id of ['m1', 'm2', 'm3', 'm5', 'm4', 'm6', 'm7', 'm8']) await solve(page, id);
  await page.getByRole('button', { name: 'De ce nu ai spus' }).click(); await next(page); await solve(page, 'm9'); await page.getByRole('button', { name: 'Mergem la ultima ușă' }).click();
  await page.getByRole('button', { name: 'Fereastra rămâne deschisă' }).click(); await yes3(page); await expect(page.getByRole('heading', { name: 'Fereastra deschisă' })).toBeVisible(); await expect(page.getByText('Ecoul vorbește acum')).toBeVisible();
  await page.getByRole('button', { name: 'Jucați din nou' }).click(); await page.getByRole('button', { name: 'Înapoi' }).click(); await page.getByRole('button', { name: 'Jucați din nou' }).click(); await page.getByRole('button', { name: 'Da, de la capăt' }).click();
  await expect(page.getByRole('button', { name: 'Pregătim casa' })).toBeVisible(); expect(await page.evaluate(() => localStorage.getItem('casa-dintre-lumi/episode-01'))).toBeNull();
});
test('sleeping envelope, wrong answer, hints and solution confirmation', async ({ page }) => {
  await start(page); const seal = page.getByLabel('Cifrele de pe plic'); const go = page.getByRole('button', { name: 'Spuneți-i casei' });
  await seal.fill('275'); await go.click(); await expect(page.getByRole('alert')).toContainText('Vulpea'); await page.getByRole('button', { name: 'Nu găsim locul' }).click(); await page.getByRole('button', { name: 'Arată locul' }).click(); await expect(page.getByText('lângă brațul canapelei')).toBeVisible();
  await seal.fill('418'); await go.click(); await page.getByRole('radio', { name: 'Pană' }).click(); await go.click(); await expect(page.getByRole('alert')).toContainText('întuneric');
  await page.getByRole('button', { name: 'Casa ne poate ajuta?' }).click(); await page.getByRole('button', { name: 'Mai avem nevoie' }).click(); await page.getByRole('button', { name: 'Arată soluția' }).click(); await expect(page.getByText('Răspuns: SPIRALĂ')).toHaveCount(0);
  await page.getByRole('button', { name: 'Mai încercăm' }).click(); await page.getByRole('button', { name: 'Arată soluția' }).click(); await page.getByRole('button', { name: 'Da, arată' }).click(); await expect(page.getByText('Răspuns: SPIRALĂ')).toBeVisible();
  await page.reload(); await page.getByRole('button', { name: 'Continuați aventura' }).click(); await expect(page.getByText('Răspuns: SPIRALĂ')).toBeVisible();
});
test('timer: pause, refresh, expiry', async ({ page }) => {
  await page.clock.install({ time: new Date('2027-01-02T18:00:00Z') }); await start(page, './', '60 de minute'); await page.clock.runFor(600_000); const c = page.getByRole('timer'); await expect(c).toHaveText('50:00');
  await page.getByRole('button', { name: 'Meniu' }).click(); await page.getByRole('button', { name: 'Pauză' }).click(); await page.clock.runFor(300_000); await page.getByRole('button', { name: 'Continuăm' }).click(); await expect(c).toHaveText(/^(50:00|49:5\d)$/);
  const left = async () => { const [m, x] = (await c.textContent())!.split(':').map(Number); return m * 60 + x; }; const now = () => page.evaluate(() => Date.now()); const t0 = await now(), a = await left();
  await page.reload(); await page.getByRole('button', { name: 'Continuați aventura' }).click(); const b = await left(), t1 = await now(); expect(Math.abs((a - b) - (t1 - t0) / 1000)).toBeLessThan(2.5); await page.clock.fastForward(3_100_000);
  await expect(page.getByRole('heading', { name: 'Ceasul din hol s-a oprit' })).toBeVisible(); await next(page); await open(page, 'm1'); await stage(page, M.m1.stages[0]); await expect(page.getByText('Rama ferestrei')).toBeVisible();
});
test('preparation: choose places and hide in turns', async ({ page }) => {
  await page.goto('./'); await page.getByRole('button', { name: 'Pregătim casa' }).click(); const places = page.getByRole('group', { name: 'Locuri din casă' }).getByRole('button'); expect(await places.count()).toBe(14);
  for (let i = 0; i < 6; i++) await places.nth(i).click(); await expect(page.getByRole('button', { name: 'Mai departe' })).toBeDisabled(); await places.nth(5).click(); await page.getByRole('button', { name: 'Mai departe' }).click();
  await page.getByRole('button', { name: 'Le împărțim la trei' }).click(); const seen: string[] = [];
  for (let i = 0; i < 3; i++) { await page.getByRole('button', { name: 'Arată-mi locurile' }).click(); await expect(page.locator('.hide li')).toHaveCount(3); seen.push(...await page.locator('.hide b').allTextContents()); await page.getByRole('button', { name: i < 2 ? 'Gata, urmează altcineva' : 'Totul e ascuns' }).click(); }
  expect(new Set(seen).size).toBe(9); await page.getByRole('button', { name: 'Începem aventura' }).click(); await next(page); await expect(page.getByText('Am brațe și nu îmbrățișez')).toHaveCount(0);
});
test('sounds: transcript, lights, missing file, mute', async ({ page }) => {
  await start(page); for (const id of ['m1', 'm2', 'm3', 'm4', 'm5']) await solve(page, id); await open(page, 'm7'); await page.getByRole('button', { name: 'Transcriere' }).click(); await expect(page.getByText('două bătăi, apoi cinci bătăi')).toBeVisible();
  await page.getByRole('button', { name: 'Arată-l ca lumină' }).click(); await expect(page.locator('.lamp.lit')).toBeVisible(); await page.getByRole('button', { name: 'Meniu' }).click(); await page.getByLabel('Sunet pornit').uncheck(); await page.getByRole('button', { name: 'Înapoi la joc' }).click(); await page.getByRole('button', { name: 'Transcriere' }).click();
  await page.route('**/*.mp3', r => r.abort()); await page.evaluate(async () => { for (const k of await caches.keys()) await caches.delete(k); HTMLMediaElement.prototype.play = () => Promise.reject(new Error('x')); });
  await page.getByRole('button', { name: 'Ascultați bătăile scării' }).click(); await expect(page.getByText('Sunetul nu a pornit')).toBeVisible(); await expect(page.getByText('două bătăi, apoi cinci bătăi')).toBeVisible();
});
test('works offline after the first visit', async ({ page, context }) => {
  await page.goto('./'); await page.evaluate(() => navigator.serviceWorker.ready); await expect.poll(() => page.evaluate(async () => (await (await caches.open('casa-3.0.0')).keys()).length), { timeout: 15000 }).toBeGreaterThan(12);
  await context.setOffline(true); await page.reload(); await page.getByRole('button', { name: 'Plicurile sunt deja ascunse' }).click(); await page.getByRole('button', { name: 'Probă de sunet' }).click(); await expect(page.getByText('Dacă ați auzit trei bătăi')).toBeVisible(); await page.getByRole('button', { name: 'Începem aventura' }).click(); await next(page); await solve(page, 'm1');
});
test('keyboard only', async ({ page }) => {
  await page.goto('./'); await page.getByRole('button', { name: 'Plicurile sunt deja ascunse' }).focus(); await page.keyboard.press('Enter'); await page.getByRole('button', { name: 'Începem aventura' }).press('Enter'); await page.getByRole('button', { name: 'Mergem mai departe' }).press('Enter');
  await page.getByLabel('Cifrele de pe plic').focus(); await page.keyboard.type('418'); await page.keyboard.press('Enter'); await page.getByRole('radio', { name: 'Spirală' }).press('Space'); await page.getByRole('button', { name: 'Spuneți-i casei' }).press('Enter'); await expect(page.getByText('Rama ferestrei')).toBeVisible();
});
test('standalone file opens from disk, without network', async ({ page, context }) => {
  const f = fileURLToPath(new URL('../dist-standalone/index.html', import.meta.url)); expect(existsSync(f)).toBe(true); const net: string[] = []; page.on('request', r => { if (/^https?:/.test(r.url())) net.push(r.url()); });
  await context.setOffline(true); await start(page, 'file://' + f); await solve(page, 'm1'); await solve(page, 'm2'); await page.reload(); await page.getByRole('button', { name: 'Continuați aventura' }).click(); await expect(page.getByRole('heading', { name: 'Coridorul ecoului' })).toBeVisible(); expect(net).toEqual([]);
});
