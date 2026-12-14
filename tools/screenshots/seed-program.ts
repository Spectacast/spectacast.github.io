// Adds the invented Demo Congress 2027's running order to a database seed-pass.ts made, for the
// screenshots of Spectacast Program: four screens, a day of talks and live cases, one on air at the
// snapshot time. No real person or hospital appears.
//   node tools/screenshots/seed-program.ts <pass repo> <database file> <event id> <snapshot ISO> [en|de|es|it]
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';
import { pathToFileURL } from 'node:url';

const [passRepo, dbFile, eventId, snapshot, lang = 'en'] = process.argv.slice(2);
if (!passRepo || !dbFile || !eventId || !snapshot)
  throw new Error('usage: seed-program.ts <pass repo> <database file> <event id> <snapshot ISO> [lang]');
const { ProgramStore } = await import(pathToFileURL(path.resolve(passRepo, 'src/program/store.ts')).href);

const T = {
  en: {
    city: ['Lakeside', 'Northbridge', 'Westport', 'Eastfield', 'Hillcrest'],
    hospital: (c: string) => `${c} General Hospital`,
    what: ['Opening and welcome', 'Live case: laparoscopic cholecystectomy', 'Keynote: twenty years of keyhole surgery',
      'Live case: robotic hernia repair', 'Video session: tips and tricks', 'Live case: colorectal resection',
      'Panel: training the next generation', 'Live case: bariatric bypass', 'Lunch symposium', 'Live case: adrenalectomy',
      'Best papers', 'Live case: liver resection', 'Complications and how to avoid them', 'Closing'],
  },
  de: {
    city: ['Seestadt', 'Nordbrück', 'Westhafen', 'Ostfeld', 'Hügelheim'],
    hospital: (c: string) => `Klinikum ${c}`,
    what: ['Eröffnung und Begrüßung', 'Live-OP: laparoskopische Cholezystektomie', 'Keynote: zwanzig Jahre Schlüssellochchirurgie',
      'Live-OP: robotische Hernienversorgung', 'Videositzung: Tipps und Tricks', 'Live-OP: kolorektale Resektion',
      'Podium: die nächste Generation ausbilden', 'Live-OP: bariatrischer Bypass', 'Lunch-Symposium', 'Live-OP: Adrenalektomie',
      'Beste Beiträge', 'Live-OP: Leberresektion', 'Komplikationen vermeiden', 'Abschluss'],
  },
  es: {
    city: ['Lagovista', 'Puentenorte', 'Puertoeste', 'Campoeste', 'Altocerro'],
    hospital: (c: string) => `Hospital General de ${c}`,
    what: ['Inauguración y bienvenida', 'Cirugía en directo: colecistectomía laparoscópica', 'Conferencia: veinte años de cirugía mínimamente invasiva',
      'Cirugía en directo: hernia robótica', 'Sesión de vídeos: trucos y consejos', 'Cirugía en directo: resección colorrectal',
      'Mesa redonda: formar a la próxima generación', 'Cirugía en directo: bypass bariátrico', 'Simposio del almuerzo', 'Cirugía en directo: adrenalectomía',
      'Mejores comunicaciones', 'Cirugía en directo: resección hepática', 'Complicaciones y cómo evitarlas', 'Clausura'],
  },
  it: {
    city: ['Lagofiorito', 'Pontenord', 'Portovest', 'Campest', 'Collealto'],
    hospital: (c: string) => `Ospedale di ${c}`,
    what: ['Apertura e benvenuto', 'Chirurgia in diretta: colecistectomia laparoscopica', 'Lettura: vent’anni di chirurgia mininvasiva',
      'Chirurgia in diretta: ernia robotica', 'Sessione video: trucchi e consigli', 'Chirurgia in diretta: resezione colorettale',
      'Tavola rotonda: formare la prossima generazione', 'Chirurgia in diretta: bypass bariatrico', 'Simposio del pranzo', 'Chirurgia in diretta: surrenectomia',
      'Migliori contributi', 'Chirurgia in diretta: resezione epatica', 'Complicanze: come evitarle', 'Chiusura'],
  },
}[lang as 'en' | 'de' | 'es' | 'it'];
if (!T) throw new Error(`no demo texts in "${lang}"`);
const PEOPLE = ['Dr. Elena Ortega', 'Prof. Jonas Becker', 'Dr. Giulia Marini', 'Dr. Mateo Castillo', 'Prof. Clara Vogel',
  'Dr. Pietro Gallo', 'Dr. Nora Hartmann', 'Prof. Diego Serrano', 'Dr. Lea Brandt', 'Dr. Marco Fontana'];

const db = new DatabaseSync(dbFile);
const store = new ProgramStore(db);
store.updateSettings(eventId, { channels: [1, 2, 3, 4] });
const now = new Date(snapshot);
const day = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Berlin' }).format(now);
const hm = (d: Date) => new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Berlin', hour: '2-digit', minute: '2-digit' }).format(d);
const minutesFromNow = (m: number) => new Date(now.getTime() + m * 60_000);

// Per screen: [minutes from 08:30, length, item, type]. Screen 1 is the main hall's stream.
const rows: [number, number, number, number, string][] = [
  [1, 0, 30, 0, 'info'], [1, 30, 90, 1, 'zoom'], [1, 120, 45, 2, ''], [1, 180, 90, 3, 'zoom'], [1, 300, 60, 8, 'info'],
  [1, 390, 90, 5, 'zoom'], [1, 480, 60, 13, 'info'],
  [2, 30, 60, 4, 'vod'], [2, 120, 90, 7, 'zoom'], [2, 240, 60, 6, ''], [2, 330, 90, 9, 'zoom'], [2, 450, 60, 10, ''],
  [3, 60, 120, 11, 'zoom'], [3, 210, 60, 12, ''], [3, 300, 135, 5, 'vod-zoom'], [3, 450, 45, 4, 'vod'],
  [4, 90, 60, 10, ''], [4, 180, 120, 1, 'zoom-card'], [4, 330, 60, 6, ''], [4, 420, 90, 3, 'zoom'],
];
let n = 0;
for (const [channel, from, minutes, what, type] of rows) {
  const city = T.city[n % T.city.length]!;
  const isCase = type === 'zoom' || type === 'zoom-card' || type === 'vod-zoom';
  const c = store.add(eventId, {
    surgeon: PEOPLE[n % PEOPLE.length]!, title: T.what[what]!, hospital: isCase ? T.hospital(city) : '',
    city: isCase ? city : '', day, channel, minutes, type, zoom: isCase ? channel : null,
    clip: type.startsWith('vod') ? `case-${n + 1}.mp4` : '',
  }, 'demo');
  n++;
  // Its start, in Berlin time, from 08:30.
  const [h, m] = [8 + Math.floor((30 + from) / 60), (30 + from) % 60];
  const start = `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}`;
  store.update(eventId, c.id, { start }, 'demo');
  // What already ran is done, and what runs at the snapshot is on air.
  const snapHM = hm(now);
  const endHM = (() => { const t = h * 60 + m + minutes; return `${String(Math.floor(t / 60)).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`; })();
  const raw = store.get(eventId, c.id);
  const at = (hhmm: string) => {
    const [hh, mm] = hhmm.split(':').map(Number) as [number, number];
    const snapMin = Number(snapHM.slice(0, 2)) * 60 + Number(snapHM.slice(3));
    return minutesFromNow(hh * 60 + mm - snapMin).toISOString();
  };
  if (endHM <= snapHM) (store as any).save({ ...raw, status: 'done', startedAt: at(start), endedAt: at(endHM) });
  else if (start <= snapHM) (store as any).save({ ...raw, status: 'live', startedAt: at(start) });
}
console.log(JSON.stringify({ cases: store.cases(eventId).length, day }));
db.close();
