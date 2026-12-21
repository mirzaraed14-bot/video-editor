// list-imgs.mjs <url> [url...] : headless page visit, prints status + every picture >= 280 px (natural size, alt, caption, url)
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
const base = join(process.env.LOCALAPPDATA, 'npm-cache', '_npx'); let pick = null;
for (const d of readdirSync(base)) { const nm = join(base, d, 'node_modules'), pc = join(nm, 'puppeteer-core', 'package.json'); if (!existsSync(pc)) continue;
  const v = JSON.parse(readFileSync(pc)).version.split('.').reduce((a, b, i) => a + (parseInt(b, 10) || 0) / 1000 ** i, 0); if (!pick || v > pick.v) pick = { v, nm }; }
const entry = ['lib/puppeteer/puppeteer-core.js', 'lib/esm/puppeteer/puppeteer-core.js'].map(e => join(pick.nm, 'puppeteer-core', e)).find(existsSync);
const puppeteer = await import(pathToFileURL(entry).href);
const b = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true, args: ['--mute-audio'] });
for (const u of process.argv.slice(2)) { const p = await b.newPage(); await p.setViewport({ width: 1600, height: 1200 });
  try { const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 }); console.log('##', r?.status(), u);
    await p.evaluate(async () => { for (let y = 0; y < Math.min(document.body.scrollHeight, 14000); y += 900) { scrollTo(0, y); await new Promise(r => setTimeout(r, 200)); } });
    const L = await p.evaluate(() => [...document.querySelectorAll('img')].filter(i => i.naturalWidth >= 280).map(i => { const c = i.closest('figure')?.querySelector('figcaption')?.textContent || ''; return `${i.naturalWidth}x${i.naturalHeight} | ${(i.alt || '').slice(0, 90)} | ${c.trim().replace(/\s+/g, ' ').slice(0, 80)} | ${i.currentSrc || i.src}`; }));
    console.log([...new Set(L)].slice(0, 16).join('\n')); } catch (e) { console.log('ERR', e.message.split('\n')[0]); } finally { await p.close(); } }
await b.close();
