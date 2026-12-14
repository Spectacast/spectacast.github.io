// Screenshots of Spectacast Program (Pass's /program) with the Demo Congress 2027, for the website.
//   node tools/screenshots/shot-program.js <pass repo> <output folder>
// For each language: seeds a fresh database (seed-pass.ts, then seed-program.ts), starts the hub on
// port 4899 with a hub token and its clock at the snapshot (fake-clock.mjs), sets the browser clock to 15:31 in Berlin and takes the timeline.
const { chromium } = require('playwright');
const { execFileSync, spawn } = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const [passRepo, out] = process.argv.slice(2);
if (!passRepo || !out) throw new Error('usage: shot-program.js <pass repo> <output folder>');
fs.mkdirSync(out, { recursive: true });
const node = ['--disable-warning=ExperimentalWarning'];
const base = 'http://localhost:4899';
const token = 'demo-hub-token';
let hub = null;

(async () => {
  const b = await chromium.launch();
  for (const lang of ['en', 'de', 'es', 'it']) {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'program-demo-'));
    const db = path.join(tmp, 'demo.db');
    const info = JSON.parse(execFileSync('node', [...node, path.join(__dirname, 'seed-pass.ts'), passRepo, db, lang]).toString());
    execFileSync('node', [...node, path.join(__dirname, 'seed-program.ts'), passRepo, db, info.event, info.snapshotAt, lang]);
    hub = spawn('node', [...node, '--import', path.join(__dirname, 'fake-clock.mjs'), 'src/main.ts', '--db', db, '--port', '4899', '--https-port', '0'],
      { cwd: passRepo, stdio: 'ignore', env: { ...process.env, PASS_TOKEN: token, FAKE_NOW: info.snapshotAt } });
    for (let i = 0; i < 50; i++) { try { await fetch(base + '/hub.json'); break; } catch { await new Promise((r) => setTimeout(r, 200)); } }
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: 'light', timezoneId: 'Europe/Berlin', locale: lang });
    await ctx.addInitScript(([k, l]) => { localStorage.setItem('pass.program.key', k); localStorage.setItem('pass.lang', l); localStorage.setItem('pass.program.inboxFolded', '1'); }, [token, lang]);
    const pg = await ctx.newPage();
    await pg.clock.setFixedTime(new Date(info.snapshotAt));
    await pg.goto(`${base}/program?event=${info.event}`); await pg.waitForTimeout(2000);
    await pg.screenshot({ path: `${out}/program-timeline-${lang}.png` });
    await ctx.close();
    hub.kill('SIGKILL'); await new Promise((r) => (hub.exitCode !== null || hub.signalCode ? r() : hub.once('exit', r))); hub = null;
    fs.rmSync(tmp, { recursive: true, force: true });
  }
  await b.close();
  console.log('Program screenshots in', out);
})().catch((e) => { hub?.kill('SIGKILL'); console.error(e); process.exit(1); });
