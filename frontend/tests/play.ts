import { expect, type Page } from '@playwright/test'; import { readFileSync } from 'node:fs';
const at = (p: string) => JSON.parse(readFileSync(new URL(`../../episodes/episode-01/${p}`, import.meta.url), 'utf8'));
export const ep = at('episode.json'); export const M = Object.fromEntries(ep.missions.map((i: string) => [i, at(`missions/${i}.json`)]));
export const next = (p: Page) => p.getByRole('button', { name: 'Mergem mai departe' }).click();
export async function start(p: Page, url = './', mode = '90 de minute') {
  await p.goto(url); await p.getByRole('button', { name: 'Plicurile sunt deja ascunse' }).click();
  await p.getByLabel('Numele echipei').fill('Familia Ștefănescu'); await p.getByLabel('Prenume 1').fill('Ioana'); await p.getByRole('radio', { name: mode }).click();
  await p.getByRole('button', { name: 'Începem aventura' }).click(); await next(p);
}
export async function open(p: Page, id: string) {
  const tab = p.getByRole('tab', { name: M[id].title }); if (await tab.count()) await tab.click();
  await expect(p.getByRole('heading', { level: 1, name: M[id].title })).toBeVisible();
  await expect(p.locator('.voice')).toHaveCount(1); await p.getByLabel('Cifrele de pe plic').fill(ep.envelopes[M[id].envelope].seal); await p.getByRole('button', { name: 'Spuneți-i casei' }).click();
}
export async function stage(p: Page, st: any) {
  await expect(p.getByRole('heading', { name: st.prompt })).toBeVisible(); const a = st.answer; const lab = (i: string) => a.options.find((o: any) => o.id === i).label;
  if (a.type === 'text') await p.getByLabel('Răspunsul vostru').fill(a.accept[0]);
  if (a.type === 'texts') for (const f of a.fields) await p.getByLabel(f.label).fill(f.accept[0]);
  if (a.type === 'choice') await p.getByRole('radio', { name: lab(a.value), exact: true }).click();
  if (a.type === 'choices') for (const [i, s] of a.slots.entries()) await p.getByRole('radiogroup', { name: s }).getByRole('radio', { name: lab(a.value[i]) }).click();
  if (a.type === 'sequence') for (const v of a.value) await p.getByRole('button', { name: lab(v), exact: true }).click();
  await p.getByRole('button', { name: 'Spuneți-i casei' }).click();
}
export async function solve(p: Page, id: string) { await open(p, id); for (const [i, st] of M[id].stages.entries()) { await stage(p, st); if (i < M[id].stages.length - 1 && st.midline) await next(p); } await next(p); }
export async function overflow(p: Page) { expect(await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), 'horizontal overflow').toBeLessThanOrEqual(0); }
