#!/usr/bin/env node
// Spectacast page check: opens every page of a module in English, German, Spanish and Italian,
// light and dark, and fails when a page
//   - stays blank (almost no visible text),
//   - throws a script error or logs a console error,
//   - shows "undefined", "[object Object]", "NaN" or a {placeholder} that was never filled,
//   - shows in DE, ES or IT a sentence that is word for word the English one (a missing translation).
// It saves a screenshot of each page in each language and theme, so a reviewer can look.
//
// Use: node check-pages.mjs [config.json]   (default: page-check.json in the current folder)
// Needs Playwright (npm i --no-save playwright; npx playwright install chromium).
//
// config.json:
// {
//   "start": "node src/main.ts --serve --port {port}", // optional: started here, stopped at the end
//   "base": "http://127.0.0.1:{port}",                  // {port}: a free port picked for this run, so two
//                                                       // runs on one machine never test each other's server
//                                                       // (also filled in "setup" and "env"; PAGE_CHECK_PORT)
//   "pages": [{ "name": "control", "path": "/" , "waitFor": "#langSeg" },
//             { "name": "clock", "path": "/clock", "languageMenu": false },  // follows the browser's language
//             { "name": "org", "path": "/", "click": "a[href^='#org/']" }],  // a click after loading
//   "ignoreConsole": ["regex of a console error, or of an answer like '401 GET /api/me', that is expected"],
//   "sameInEveryLanguage": ["OBS", "Zoom", "Spectacast"],  // words that are rightly not translated
//   "ignoreText": ["^Spectacast Translator \\d"],          // regex of whole texts that may stay English
//   "languageParam": "lang",                               // pick the language by ?lang=xx, not the menu
//   "storage": { "pass.token": "check" },                  // localStorage set before each page loads
//   "setup": "node scripts/page-check-setup.mjs",          // run once before start (seed data, sign in)
//   "storageState": "page-check/state.json",              // cookies the setup saved (Playwright format);
//                                                         // a page with "signedOut": true opens without them
//   "out": "page-check"                                    // screenshots folder
// }
//
// Copied into each module by design/sync.sh; change it in the design folder of the website repo.
import { execSync, spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:net';
import { join, resolve } from 'node:path';

const LANGUAGES = ['en', 'de', 'es', 'it'];
const THEMES = ['light', 'dark'];
const configPath = resolve(process.argv[2] ?? 'page-check.json');
const config = JSON.parse(readFileSync(configPath, 'utf8'));
await fillPort(config);
const out = resolve(config.out ?? 'page-check');
const ignoreConsole = (config.ignoreConsole ?? []).map((r) => new RegExp(r));
const ignoreText = (config.ignoreText ?? []).map((r) => new RegExp(r));
// Names, units and codes read the same in every language; a sentence of only these is never "left in English".
const same = new Set(
  [
    'Spectacast',
    'Director',
    'Translator',
    'Meet',
    'Mic',
    'Pass',
    'Program',
    'Account',
    'OBS',
    'Zoom',
    'NDI',
    'OSC',
    'MIDI',
    'API',
    'PIN',
    'URL',
    'IP',
    'OK',
    'EN',
    'DE',
    'ES',
    'IT',
    'Auto',
  ]
    .concat(config.sameInEveryLanguage ?? [])
    .map((w) => w.toLowerCase()),
);

let chromium;
try {
  // The module's own node_modules first, then NODE_PATH (a runner or machine that has it installed once).
  ({ chromium } = createRequire(join(process.cwd(), 'x.js'))('playwright'));
} catch {
  console.error(
    'check-pages: Playwright is missing. Run: npm i --no-save playwright && npx playwright install chromium',
  );
  process.exit(2);
}

/** A port nobody listens on now, from the system. */
function freePort() {
  return new Promise((done, fail) => {
    const server = createServer();
    server.on('error', fail);
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      server.close(() => done(port));
    });
  });
}

/** Puts one free port in place of {port} in start, base, setup and env (and in PAGE_CHECK_PORT). */
async function fillPort(c) {
  const all = JSON.stringify([c.start, c.base, c.setup, c.env]);
  if (!all.includes('{port}')) return;
  const port = String(await freePort());
  const fill = (v) => (typeof v === 'string' ? v.replaceAll('{port}', port) : v);
  c.start = fill(c.start);
  c.base = fill(c.base);
  c.setup = fill(c.setup);
  c.env = Object.fromEntries(Object.entries(c.env ?? {}).map(([k, v]) => [k, fill(v)]));
  c.env.PAGE_CHECK_PORT = port;
}

/** True when something answers at url now. */
async function answers(url) {
  try {
    await fetch(url, { signal: AbortSignal.timeout(2000) });
    return true;
  } catch {
    return false;
  }
}

/** Starts the module's server and waits until base answers (30 s at most). */
async function start() {
  if (!config.start) return null;
  // Something else already on base (another run on this machine, a server left over) would be tested
  // instead of ours: stop here rather than check the wrong server.
  if (await answers(config.base))
    throw new Error(`something already answers at ${config.base}: use "{port}" in start and base`);
  const child = spawn(config.start, {
    shell: true,
    detached: true,
    stdio: ['ignore', 'pipe', 'pipe'],
    env: { ...process.env, ...(config.env ?? {}) },
  });
  let log = '';
  child.stdout.on('data', (d) => (log += d));
  child.stderr.on('data', (d) => (log += d));
  for (let i = 0; i < 60; i++) {
    if (child.exitCode !== null) throw new Error(`server stopped at start:\n${log}`);
    if (await answers(config.base)) {
      // Ours must still be running: a server that could not take the port has stopped by now.
      await new Promise((r) => setTimeout(r, 300));
      if (child.exitCode !== null) throw new Error(`server stopped at start:\n${log}`);
      return child;
    }
    await new Promise((r) => setTimeout(r, 500));
  }
  stop(child);
  throw new Error(`server did not answer at ${config.base} within 30 s:\n${log}`);
}

/** Stops the server and everything it started (the shell runs it in its own process group). */
function stop(child) {
  try {
    process.kill(-child.pid, 'SIGTERM');
  } catch {
    child.kill();
  }
}

/** Visible text pieces of the page: one entry per text node a person can see, trimmed. */
function visibleTexts() {
  const texts = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const t = n.textContent.replace(/\s+/g, ' ').trim();
    if (!t) continue;
    const el = n.parentElement;
    if (!el || el.closest('script,style,noscript,template,[translate="no"],code,pre,kbd,.sc-mono'))
      continue;
    // Text a page marks as English on purpose (lang="en" inside a page in another language, e.g. a
    // driver's own help) is not a missing translation.
    const marked = el.closest('[lang]');
    if (
      marked &&
      marked !== document.documentElement &&
      marked.lang.startsWith('en') &&
      !document.documentElement.lang.startsWith('en')
    )
      continue;
    if (!el.checkVisibility?.({ checkOpacity: true, checkVisibilityCSS: true })) continue;
    const box = el.getBoundingClientRect();
    if (box.width === 0 || box.height === 0) continue;
    texts.push(t);
  }
  return texts;
}

/** Picks a language with the standard Spectacast language menu (apps.js or the same markup by hand). */
async function pickLanguage(page, lang) {
  return page.evaluate((lang) => {
    const b = document.querySelector(
      `.sc-menu--lang button[lang="${lang}"], .sc-menu--lang [data-lang="${lang}"], [data-lang="${lang}"]`,
    );
    if (!b) return false;
    b.click();
    return true;
  }, lang);
}

/** The page's address; with languageParam the language rides in the query (?lang=de). */
function pageUrl(path, lang) {
  const url = new URL(config.base + path);
  if (config.languageParam) url.searchParams.set(config.languageParam, lang);
  return url.href;
}

/** A sentence a translator should have changed: real words, not only names and codes. */
function wordy(text) {
  const words = text.toLowerCase().match(/[a-zà-ÿ]{3,}/g) ?? [];
  return words.filter((w) => !same.has(w)).length >= 2;
}

const problems = [];
if (config.setup)
  execSync(config.setup, { stdio: 'inherit', env: { ...process.env, ...(config.env ?? {}) } });
const server = await start();
const browser = await chromium.launch();
try {
  mkdirSync(out, { recursive: true });
  for (const spec of config.pages) {
    const english = new Set();
    for (const lang of LANGUAGES) {
      for (const theme of THEMES) {
        const context = await browser.newContext({
          colorScheme: theme,
          viewport: { width: 1440, height: 900 },
          locale: lang,
          ...(config.storageState && !spec.signedOut
            ? { storageState: resolve(config.storageState) }
            : {}),
        });
        if (config.storage)
          await context.addInitScript(
            (items) =>
              Object.entries(items).forEach(
                ([k, v]) => localStorage.getItem(k) ?? localStorage.setItem(k, v),
              ),
            config.storage,
          );
        const page = await context.newPage();
        const where = `${spec.name} ${lang} ${theme}`;
        page.on('pageerror', (e) => problems.push(`${where}: script error: ${e.message}`));
        page.on('response', (r) => {
          if (r.status() < 400) return;
          const line = `${r.status()} ${r.request().method()} ${r.url().replace(config.base, '')}`;
          if (!ignoreConsole.some((re) => re.test(line))) problems.push(`${where}: answer ${line}`);
        });
        page.on('console', (m) => {
          if (m.type() !== 'error') return;
          // A failed request is reported above with its address.
          if (m.text().startsWith('Failed to load resource')) return;
          const text = m.text();
          if (!ignoreConsole.some((r) => r.test(text)))
            problems.push(`${where}: console error: ${text}`);
        });
        // 'load', not 'networkidle': live pages keep a stream open. Then a moment for the first data.
        await page
          .goto(pageUrl(spec.path, lang), { waitUntil: 'load', timeout: 20000 })
          .catch((e) => problems.push(`${where}: did not load: ${e.message}`));
        await page.waitForTimeout(spec.settle ?? 1200);
        if (spec.click)
          await page
            .click(spec.click, { timeout: 5000 })
            .then(() => page.waitForTimeout(spec.settle ?? 1200))
            .catch(() => problems.push(`${where}: nothing to click at ${spec.click}`));
        if (spec.waitFor)
          await page
            .waitForSelector(spec.waitFor, { timeout: 10000 })
            .catch(() => problems.push(`${where}: ${spec.waitFor} never appeared`));
        if (
          lang !== 'en' &&
          spec.languageMenu !== false &&
          !config.languageParam &&
          !(await pickLanguage(page, lang))
        )
          problems.push(`${where}: no ${lang.toUpperCase()} in the language menu`);
        await page.waitForTimeout(400);
        await page.evaluate((theme) => (document.documentElement.dataset.theme = theme), theme);
        const texts = await page.evaluate(visibleTexts);
        const all = texts.join(' ');
        if (all.length < 10)
          problems.push(`${where}: page looks blank (${all.length} characters of text)`);
        for (const bad of ['undefined', '[object Object]', 'NaN', 'null']) {
          if (
            texts.some((t) => new RegExp(`(^|\\W)${bad.replace(/[[\]]/g, '\\$&')}(\\W|$)`).test(t))
          )
            problems.push(`${where}: shows "${bad}"`);
        }
        for (const t of texts)
          if (/\{[a-zA-Z_]+\}/.test(t)) problems.push(`${where}: unfilled placeholder in "${t}"`);
        const htmlLang = await page.evaluate(() => document.documentElement.lang);
        if (htmlLang && !htmlLang.startsWith(lang))
          problems.push(`${where}: <html lang="${htmlLang}">`);
        if (theme === 'light') {
          if (lang === 'en')
            texts
              .filter((t) => wordy(t) && !ignoreText.some((r) => r.test(t)))
              .forEach((t) => english.add(t));
          else
            for (const t of new Set(texts))
              if (english.has(t)) problems.push(`${where}: still English: "${t.slice(0, 90)}"`);
        }
        await page.screenshot({
          path: join(out, `${spec.name}-${lang}-${theme}.png`),
          fullPage: true,
        });
        await context.close();
      }
    }
  }
} finally {
  await browser.close();
  if (server) stop(server);
}

const unique = [...new Set(problems)];
writeFileSync(join(out, 'problems.txt'), unique.join('\n') + '\n');
if (unique.length) {
  console.error(
    `check-pages: ${unique.length} problem(s)\n` + unique.map((p) => '  ' + p).join('\n'),
  );
  process.exit(1);
}
console.log(
  `check-pages: ${config.pages.length} page(s) OK in ${LANGUAGES.length} languages, light and dark. Screenshots in ${out}`,
);
