"""The overview film: the venue picture of the home page, played step by step with captions (39 s, no sound).

  python3 -m http.server 8123          in the repository's folder, in another terminal
  python3 tools/film/make.py           writes out/film-<lang>.html, pages that play themselves (1920 x 1080)
  node tools/film/record.js            records each page and writes img/film/overview-<lang>.mp4 and .webp

The drawing and its texts come from the site's own sources, so the film says what the site says. Record it
again after a change to src/venue.py, to the venue's styles in site.css or to the texts of its five steps."""
import sys, html, pathlib, re
REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'src'))
import visuals, venue as V, home_texts as T, build  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent / 'out'
OUT.mkdir(exist_ok=True)
EYE = 'Software for hybrid congresses, events and meetings'
H1 = 'Run a hybrid congress from one control room.'
INTRO = {'en': 'One venue. Two halls, the doors, a control room, and the people online.',
         'de': 'Eine Location. Zwei Säle, der Einlass, die Regie und die Zugeschalteten.',
         'es': 'Un recinto. Dos salas, los accesos, la sala de control y quienes están en línea.',
         'it': 'Una sede. Due sale, gli ingressi, la regia e chi è online.'}
TITLES = {'Meet': 'Remote speakers on screen', 'Director': 'Every hall on one screen', 'Mic': 'Phones as microphones',
          'Translator': 'Live translation', 'Pass': 'Badges and attendance'}
STEP = 5200  # ms per step


def tr(lang, t):
    return t if lang == 'en' else T.BODY[t][lang]


logo = re.search(r'<svg.*?</svg>', build.header('en', 'home'), re.S).group(0)
CSS = '''
html, body { margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #0c0d10; }
.film { position: relative; width: 1920px; height: 1080px; background: #0c0d10; color: #f4f1ea; font-family: var(--sc-font); }
.film::before { content: ""; position: absolute; inset: 0; background: radial-gradient(circle at 1px 1px, rgba(244,241,234,.08) 1px, transparent 1.6px) 0 0 / 32px 32px; -webkit-mask-image: radial-gradient(ellipse 55% 75% at 34% 50%, #000 20%, transparent 78%); }
.card { position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: center; padding: 0 160px; opacity: 0; transition: opacity .7s; }
.card.show { opacity: 1; }
.card .brand { display: flex; align-items: center; gap: 40px; font: 800 190px/1 var(--sc-font-display); letter-spacing: -0.04em; margin-bottom: 64px; }
.card .brand svg { width: 144px; height: 198px; }
.card .eye { display: flex; align-items: center; gap: 24px; font: 600 34px/1.3 var(--sc-font); letter-spacing: .1em; text-transform: uppercase; color: #c3c7cf; margin: 0 0 30px; }
.card .eye i { width: 64px; height: 4px; background: #9aa0ab; }
.card h1 { font: 800 136px/.98 var(--sc-font-display); letter-spacing: -0.035em; word-spacing: .05em; margin: 0; max-width: 1640px; text-wrap: balance; }
.card .url { display: flex; align-items: center; gap: 28px; font: 600 40px/1 var(--sc-font); color: #c3c7cf; margin-top: 72px; }
.card .url b { font-weight: 700; color: #0c0d10; background: #f4f1ea; border-radius: 999px; padding: 20px 36px; }
.stage { position: absolute; left: 0; top: 0; width: 1330px; height: 1080px; overflow: hidden; opacity: 0; transition: opacity .8s; -webkit-mask-image: linear-gradient(90deg, #000 88%, transparent); }
.stage.back { opacity: .2; }
.stage.show { opacity: 1; }
.stage .venue { position: absolute; left: 40px; top: 150px; width: 1250px; background: none !important; }
.stage .venue-svg { transition: transform 1.3s cubic-bezier(.3,.1,.2,1); }
.caps { position: absolute; left: 1310px; right: 90px; top: 0; bottom: 0; }
.cap { position: absolute; left: 0; right: 0; top: 50%; transform: translateY(-46%); opacity: 0; transition: opacity .2s; }
.cap.show { opacity: 1; transform: translateY(-50%); transition: opacity .45s .3s, transform .6s cubic-bezier(.2,.7,.2,1) .3s; }
.cap .k { display: flex; align-items: center; gap: 18px; font: 600 32px/1 var(--sc-font); color: #9aa0ab; margin: 0 0 30px; }
.cap .k i { font: 600 28px/1 var(--sc-font-mono); font-style: normal; color: #f4f1ea; border: 2px solid #4a505c; border-radius: 999px; padding: 8px 14px; }
.cap h2 { font: 800 78px/1 var(--sc-font-display); letter-spacing: -0.035em; word-spacing: .04em; margin: 0 0 32px; color: #f4f1ea; text-wrap: balance; }
.cap .t { font: 400 40px/1.36 var(--sc-font); color: #c3c7cf; margin: 0; }
.bar { position: absolute; left: 1310px; right: 90px; bottom: 90px; display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; opacity: 0; transition: opacity .5s; }
.bar.show { opacity: 1; }
.bar i { height: 4px; background: #343945; position: relative; overflow: hidden; border-radius: 2px; }
.bar i::after { content: ""; position: absolute; inset: 0; background: #f4f1ea; transform: scaleX(0); transform-origin: left; }
.bar i.done::after { transform: none; }
.bar i.now::after { animation: fill STEPms linear forwards; }
@keyframes fill { to { transform: none; } }
'''.replace('STEP', str(STEP))
JS = '''
const $ = s => document.querySelector(s), fig = $('.venue'), svg = $('.venue-svg'), caps = [...document.querySelectorAll('.cap')], bars = [...document.querySelectorAll('.bar i')];
const at = (ms, f) => setTimeout(f, ms);
const cap = n => caps.forEach(c => c.classList.toggle('show', +c.dataset.n === n));
// Where each step looks: the point of the drawing (800 x 500) it moves towards the middle, and how close it comes.
const LOOK = { 0: [400, 250, 1], 1: [255, 150, 1.28], 2: [440, 300, 1.12], 3: [610, 300, 1.42], 4: [610, 290, 1.42], 5: [190, 285, 1.42] };
const look = n => { const [x, y, k] = LOOK[n], u = 1250 / 800; svg.style.transformOrigin = (x / 8) + '% ' + (y / 5) + '%';
  svg.style.transform = 'translate(' + ((400 - x) * u * 0.75) + 'px,' + ((250 - y) * u * 0.75) + 'px) scale(' + k + ')'; };
fig.setAttribute('data-step', '0'); $('#stage').classList.add('back'); $('#c1').classList.add('show');
window.start = () => {
  at(2800, () => $('#c1').classList.remove('show'));
  at(3200, () => { $('#stage').classList.add('show'); cap(0); });
  at(7000, () => $('#bar').classList.add('show'));
  for (let i = 1; i <= 5; i++) at(7000 + (i - 1) * STEP, () => { fig.setAttribute('data-step', i); look(i); cap(i); bars.forEach((b, k) => { b.classList.toggle('done', k < i - 1); b.classList.toggle('now', k === i - 1); }); });
  at(7000 + 5 * STEP, () => { cap(-1); look(0); fig.setAttribute('data-step', '0'); $('#bar').classList.remove('show'); $('#stage').classList.remove('show'); });
  at(7900 + 5 * STEP, () => $('#c2').classList.add('show'));
  at(12600 + 5 * STEP, () => { window.done = true; });
};
'''.replace('STEP', str(STEP))

for lang in ('en', 'de', 'es', 'it'):
    names = {k: html.escape(v[lang], quote=False) for k, v in visuals.VENUE_NAMES.items()}
    caps = ''.join(
        f'<div class="cap" data-n="{i}"><p class="k"><i>{i:02d}</i>Spectacast {m}</p><h2>{html.escape(tr(lang, TITLES[m]))}</h2>'
        f'<p class="t">{html.escape(text[lang])}</p></div>' for i, (m, tab, text) in enumerate(visuals.VENUE_STEPS, 1))
    page = f'''<!doctype html><html lang="{lang}" class="sc" data-theme="dark"><head><meta charset="utf-8">
<link rel="stylesheet" href="http://localhost:8123/design/spectacast.css"><link rel="stylesheet" href="http://localhost:8123/site.css">
<style>{CSS}</style></head><body><div class="film">
<div class="card" id="c1"><div class="brand">{logo}spectacast</div><p class="eye"><i></i>{html.escape(tr(lang, EYE))}</p></div>
<div class="stage" id="stage"><figure class="viz venue on" data-surface="console"><div class="venue-stage">{V.svg(names)}</div></figure></div>
<div class="caps"><div class="cap" data-n="0"><h2 style="font-size:62px;line-height:1.08">{html.escape(INTRO[lang])}</h2></div>{caps}</div>
<div class="bar" id="bar"><i></i><i></i><i></i><i></i><i></i></div>
<div class="card" id="c2"><p class="eye"><i></i>Spectacast</p><h1>{html.escape(tr(lang, H1))}</h1><p class="url"><b>{html.escape(build.LABELS[lang]["demo"])}</b>spectacast.com</p></div>
</div><script>{JS}</script></body></html>'''
    (OUT / f'film-{lang}.html').write_text(page)
print('film pages written')
