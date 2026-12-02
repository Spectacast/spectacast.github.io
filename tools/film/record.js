// node tools/film/record.js [lang ...] : plays out/film-<lang>.html once, records it, and writes
// img/film/overview-<lang>.mp4 (1600 wide, no sound) with its still, img/film/overview-<lang>.webp.
// Needs Playwright and ffmpeg, and the site served on http://localhost:8123 (the film pages load its style sheets).
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const here = __dirname, out = path.join(here, 'out'), img = path.join(here, '..', '..', 'img', 'film');
const STILL_AT = 9500;   // ms into the film: the first step, with its caption

(async () => {
  const langs = process.argv.slice(2).length ? process.argv.slice(2) : ['en', 'de', 'es', 'it'];
  fs.mkdirSync(img, { recursive: true });
  const browser = await chromium.launch();
  for (const lang of langs) {
    const raw = path.join(out, 'raw-' + lang);
    fs.rmSync(raw, { recursive: true, force: true });
    const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, recordVideo: { dir: raw, size: { width: 1920, height: 1080 } } });
    const page = await ctx.newPage();
    await page.goto('file://' + path.join(out, 'film-' + lang + '.html'));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(600);
    const t0 = Date.now();
    await page.evaluate(() => window.start());
    await page.waitForTimeout(Math.max(0, STILL_AT - (Date.now() - t0)));
    const still = path.join(out, 'still-' + lang + '.png');
    await page.screenshot({ path: still });
    await page.waitForFunction(() => window.done, null, { timeout: 90000 });
    await ctx.close();
    const webm = path.join(raw, fs.readdirSync(raw).find(f => f.endsWith('.webm')));
    // The recording starts 0.6 s before the film does.
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '0.6', '-i', webm, '-vf', 'scale=1600:-2', '-c:v', 'libx264', '-crf', '26',
      '-preset', 'veryslow', '-pix_fmt', 'yuv420p', '-r', '30', '-movflags', '+faststart', '-an', path.join(img, `overview-${lang}.mp4`)]);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', still, '-vf', 'scale=1280:-2', '-quality', '80', path.join(img, `overview-${lang}.webp`)]);
    console.log(lang, Math.round(fs.statSync(path.join(img, `overview-${lang}.mp4`)).size / 1024) + ' KB');
  }
  await browser.close();
})();
