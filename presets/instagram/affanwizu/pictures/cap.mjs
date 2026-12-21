#!/usr/bin/env node
// cap.mjs — screenshot web pictures at their NATIVE pixel size, headlessly (never the user's Chrome).
//   node cap.mjs <list.tsv>     each line: <out.png> <TAB> <image url> [<TAB> <page that shows it>]
// Opens each image URL in headless Chrome, reads naturalWidth/Height, sizes the viewport to it and
// screenshots the image element 1:1, so the PNG is the picture as the site serves it (no rescale).
// Puppeteer-core comes from HyperFrames' npx cache, the same way workflows/page-record.mjs finds it.
import { existsSync, readdirSync, readFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { pathToFileURL } from 'node:url';

const [list] = process.argv.slice(2);
if (!list) { console.error('usage: node cap.mjs <list.tsv>'); process.exit(2); }
const npxDirs = [];
if (process.env.LOCALAPPDATA) npxDirs.push(join(process.env.LOCALAPPDATA, 'npm-cache', '_npx'));
let pick = null;
for (const [npx, d] of npxDirs.flatMap(p => existsSync(p) ? readdirSync(p).map(d => [p, d]) : [])) {
  const pc = join(npx, d, 'node_modules', 'puppeteer-core', 'package.json'); if (!existsSync(pc)) continue;
  const v = JSON.parse(readFileSync(pc)).version.split('.').reduce((a, b, i) => a + (parseInt(b, 10) || 0) / 1000 ** i, 0);
  if (!pick || v > pick.v) pick = { v, nm: join(npx, d, 'node_modules') };
}
const entry = ['lib/puppeteer/puppeteer-core.js', 'lib/esm/puppeteer/puppeteer-core.js'].map(e => join(pick.nm, 'puppeteer-core', e)).find(existsSync);
const puppeteer = await import(pathToFileURL(entry).href);
const CHROME = ['C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe']
  .find(existsSync);
const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, args: ['--hide-scrollbars', '--force-device-scale-factor=1'] });
try {
  for (const line of readFileSync(list, 'utf8').split(/\r?\n/)) {
    if (!line.trim() || line.startsWith('#')) continue;
    const [out, url, ref] = line.split('\t');
    if (existsSync(out)) { console.log(`skip (exists) ${out}`); continue; }
    mkdirSync(dirname(out), { recursive: true });
    const page = await browser.newPage();
    try {
      await page.setViewport({ width: 1200, height: 900, deviceScaleFactor: 1 });
      let r, ct = '';
      if (ref && /^https?:/.test(ref) && !/wikia\.nocookie\.net/.test(ref)) {
        // host page mode: visit the page that shows the picture, then show only that picture, loaded as an image
        r = await page.goto(ref, { waitUntil: 'domcontentloaded', timeout: 45000 });
        ct = 'page ' + (r ? r.status() : '?');
        await page.evaluate(async (u) => { document.documentElement.innerHTML = '<head></head><body style="margin:0;background:#000"></body>';
          const i = new Image(); i.src = u; document.body.appendChild(i); await i.decode().catch(() => {}); }, url);
      } else {
        r = await page.goto(url, { waitUntil: 'networkidle2', timeout: 45000 });
        ct = r ? (r.headers()['content-type'] || '') : '';
      }
      const dim = await page.evaluate(() => { const i = document.querySelector('img'); return i ? [i.naturalWidth, i.naturalHeight] : null; });
      if (!dim || !dim[0]) { console.log(`FAIL no image (${ct}) ${url}`); continue; }
      await page.setViewport({ width: dim[0], height: dim[1], deviceScaleFactor: 1 });
      await page.evaluate(() => { document.body.style.margin = '0'; const i = document.querySelector('img');
        i.style.cssText = 'position:fixed;left:0;top:0;margin:0;width:auto;height:auto;max-width:none;max-height:none'; });
      await new Promise(r => setTimeout(r, 400));
      const el = await page.$('img');
      await el.screenshot({ path: out });
      console.log(`${dim[0]}x${dim[1]}  ${out}`);
    } catch (e) { console.log(`FAIL ${e.message.split('\n')[0]} ${url}`); }
    finally { await page.close(); }
  }
} finally { await browser.close(); }
