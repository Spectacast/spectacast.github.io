// The Spectacast app switcher: one button in a page's header that opens the list of Spectacast web
// apps, so a signed-in person moves between Account, Pass, Program and the door app in one click.
// Plain JavaScript with no imports; styles are .sc-apps* in spectacast.css.
//
//   import { appSwitcher } from '/design/apps.js';
//   header.prepend(appSwitcher({ lang: 'it', current: 'pass', account: '/account', pass: '/pass' }));
//
// account / pass: where that app is on this site ('/account', '/pass', '' for a hub at the root),
// or null when this site has no such app (a hall hub has no Account). Program and the door app are
// pages of Pass. The last line points to the desktop apps on spectacast.com; set downloads: false
// where there is no internet.

const texts = {
  en: {
    apps: 'Spectacast apps',
    here: 'You are here',
    account: ['Account', 'Plans, team and PCs'],
    pass: ['Pass', 'Badges, doors and certificates'],
    program: ['Program', 'Congress program and timing'],
    door: ['Door app', 'Scan badges at a door'],
    downloads: ['Desktop apps', 'Director, Meet, Translator, Mic'],
  },
  it: {
    apps: 'App Spectacast',
    here: 'Sei qui',
    account: ['Account', 'Piani, team e PC'],
    pass: ['Pass', 'Badge, varchi e attestati'],
    program: ['Programma', 'Programma del congresso e orari'],
    door: ['App del varco', 'Scansiona i badge a un varco'],
    downloads: ['App desktop', 'Director, Meet, Translator, Mic'],
  },
  de: {
    apps: 'Spectacast-Apps',
    here: 'Sie sind hier',
    account: ['Account', 'Pläne, Team und PCs'],
    pass: ['Pass', 'Badges, Zugänge und Bescheinigungen'],
    program: ['Programm', 'Kongressprogramm und Zeitplan'],
    door: ['Zugangs-App', 'Badges an einem Zugang scannen'],
    downloads: ['Desktop-Apps', 'Director, Meet, Translator, Mic'],
  },
  es: {
    apps: 'Apps de Spectacast',
    here: 'Estás aquí',
    account: ['Account', 'Planes, equipo y PC'],
    pass: ['Pass', 'Credenciales, accesos y certificados'],
    program: ['Programa', 'Programa del congreso y horarios'],
    door: ['App de acceso', 'Escanear credenciales en un acceso'],
    downloads: ['Apps de escritorio', 'Director, Meet, Translator, Mic'],
  },
};

// The website's download page in each language.
const downloadPages = {
  en: 'https://spectacast.com/downloads/',
  it: 'https://spectacast.com/it/download/',
  de: 'https://spectacast.com/de/downloads/',
  es: 'https://spectacast.com/es/descargas/',
};

// The website's contact page (a form that reaches the right person) in each language.
const contactPages = {
  en: 'https://spectacast.com/contact/',
  it: 'https://spectacast.com/it/contatti/',
  de: 'https://spectacast.com/de/kontakt/',
  es: 'https://spectacast.com/es/contacto/',
};
const contactWords = {
  en: ['Contact', 'Contact Spectacast (opens the website)'],
  it: ['Contatti', 'Contatta Spectacast (apre il sito)'],
  de: ['Kontakt', 'Spectacast kontaktieren (öffnet die Website)'],
  es: ['Contacto', 'Contactar con Spectacast (abre la web)'],
};
const themeWords = {
  en: ['Theme', 'Auto', 'Light', 'Dark'],
  it: ['Tema', 'Auto', 'Chiaro', 'Scuro'],
  de: ['Design', 'Auto', 'Hell', 'Dunkel'],
  es: ['Tema', 'Auto', 'Claro', 'Oscuro'],
};

// 24×24 line icons, drawn in currentColor.
const icons = {
  grid: '<circle cx="5" cy="5" r="2"/><circle cx="12" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="19" cy="19" r="2"/>',
  account:
    '<circle cx="12" cy="8.5" r="3.5" fill="none"/><path d="M5 19.5c1.2-3.3 3.8-5 7-5s5.8 1.7 7 5" fill="none"/>',
  pass: '<rect x="5" y="3.5" width="14" height="17" rx="2.5" fill="none"/><path d="M10 7h4M8.5 15h7M8.5 18h4.5" fill="none"/><circle cx="12" cy="11" r="1.6" fill="none"/>',
  program:
    '<rect x="3.5" y="5" width="17" height="15" rx="2.5" fill="none"/><path d="M3.5 9.5h17M8 3v4M16 3v4M7.5 13.5h4M7.5 16.5h7" fill="none"/>',
  door: '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16M4 12h16" fill="none"/>',
  contact:
    '<path d="M4 6.5A1.5 1.5 0 0 1 5.5 5h13A1.5 1.5 0 0 1 20 6.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4 3v-3h-.5A1.5 1.5 0 0 1 4 15.5z" fill="none"/>',
  downloads:
    '<path d="M12 4v10M7.5 10l4.5 4.5 4.5-4.5M4.5 16.5v2a1.5 1.5 0 0 0 1.5 1.5h12a1.5 1.5 0 0 0 1.5-1.5v-2" fill="none"/>',
};

function svg(name, filled) {
  const ns = 'http://www.w3.org/2000/svg';
  const el = document.createElementNS(ns, 'svg');
  el.setAttribute('viewBox', '0 0 24 24');
  el.setAttribute('aria-hidden', 'true');
  if (filled) el.setAttribute('fill', 'currentColor');
  else {
    el.setAttribute('stroke', 'currentColor');
    el.setAttribute('stroke-width', '1.8');
    el.setAttribute('stroke-linecap', 'round');
    el.setAttribute('stroke-linejoin', 'round');
  }
  // Fixed markup from this file, never page data.
  el.innerHTML = icons[name];
  return el;
}

function el(tag, className, text) {
  const e = document.createElement(tag);
  if (className) e.className = className;
  if (text !== undefined) e.textContent = text;
  return e;
}

let count = 0;

/**
 * The switcher: a button and its menu, to put in a header.
 * @param {{ lang?: string, current?: string, account?: string|null, pass?: string|null,
 *           downloads?: boolean }} options
 * @returns {HTMLElement}
 */
export function appSwitcher(options = {}) {
  const t = texts[options.lang] ?? texts.en;
  const id = `sc-apps-${++count}`;
  const root = el('div', 'sc-apps');
  root.translate = false; // Pass translates its pages word by word; these are already translated.

  const toggle = el('button', 'sc-btn sc-btn--ghost sc-btn--icon sc-apps-toggle');
  toggle.type = 'button';
  toggle.title = t.apps;
  toggle.setAttribute('aria-label', t.apps);
  toggle.setAttribute('aria-haspopup', 'true');
  toggle.setAttribute('aria-expanded', 'false');
  toggle.setAttribute('aria-controls', id);
  toggle.append(svg('grid', true));

  const menu = el('nav', 'sc-apps-menu');
  menu.id = id;
  menu.hidden = true;
  menu.setAttribute('aria-label', t.apps);
  menu.append(el('p', 'sc-apps-title', t.apps));

  const item = (key, href, foot) => {
    const [name, what] = t[key];
    const a = el('a', 'sc-apps-item');
    a.href = href;
    const icon = el('span', 'sc-apps-icon');
    icon.append(svg(key));
    const text = el('span', 'sc-apps-text');
    text.append(el('span', 'sc-apps-name', name), el('span', 'sc-apps-what', what));
    a.append(icon, text);
    if (key === options.current) {
      a.setAttribute('aria-current', 'page');
      a.append(el('span', 'sc-apps-here', t.here));
    }
    if (foot) {
      a.target = '_blank';
      a.rel = 'noopener';
      const wrap = el('div', 'sc-apps-foot');
      wrap.append(a);
      return wrap;
    }
    return a;
  };

  const account = options.account;
  const pass = options.pass;
  if (typeof account === 'string') menu.append(item('account', `${account}/`));
  if (typeof pass === 'string')
    menu.append(
      item('pass', `${pass}/`),
      item('program', `${pass}/program`),
      item('door', `${pass}/scan`),
    );
  if (options.downloads !== false)
    menu.append(item('downloads', downloadPages[options.lang] ?? downloadPages.en, true));

  const links = () => [...menu.querySelectorAll('a')];
  const open = (focusFirst) => {
    menu.hidden = false;
    toggle.setAttribute('aria-expanded', 'true');
    if (focusFirst) (menu.querySelector('[aria-current]') ?? links()[0])?.focus();
  };
  const close = (focusToggle) => {
    if (menu.hidden) return;
    menu.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
    if (focusToggle) toggle.focus();
  };

  toggle.addEventListener('click', (e) => {
    if (menu.hidden) open(e.detail === 0); // keyboard (Enter/Space) moves into the list
    else close(false);
  });
  toggle.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      open(true);
    }
  });
  menu.addEventListener('keydown', (e) => {
    const all = links();
    const i = all.indexOf(document.activeElement);
    if (e.key === 'Escape') {
      e.preventDefault();
      close(true);
    } else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      const step = e.key === 'ArrowDown' ? 1 : -1;
      all[(i + step + all.length) % all.length]?.focus();
    } else if (e.key === 'Home' || e.key === 'End') {
      e.preventDefault();
      all[e.key === 'Home' ? 0 : all.length - 1]?.focus();
    }
  });
  // Clicking elsewhere or tabbing out closes it.
  document.addEventListener('pointerdown', (e) => {
    if (!root.contains(e.target)) close(false);
  });
  root.addEventListener('focusout', (e) => {
    if (e.relatedTarget && !root.contains(e.relatedTarget)) close(false);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !menu.hidden) close(true);
  });

  root.append(toggle, menu);
  return root;
}

/**
 * The link to the website's contact form, for the header tools (same words and place in every app).
 * @param {{ lang?: string, about?: 'support'|'demo'|'billing'|'privacy' }} options
 * @returns {HTMLAnchorElement}
 */
export function contactLink(options = {}) {
  const lang = contactPages[options.lang] ? options.lang : 'en';
  const a = el('a', 'sc-header-link sc-contact');
  a.href = contactPages[lang] + '?about=' + (options.about || 'support');
  a.target = '_blank';
  a.rel = 'noopener';
  a.title = contactWords[lang][1];
  a.setAttribute('aria-label', contactWords[lang][0]);
  a.append(svg('contact'), el('span', '', contactWords[lang][0]));
  return a;
}

/** The contact page's address in that language. */
export function contactUrl(lang) {
  return contactPages[lang] || contactPages.en;
}

// 24×24 icons for the menu buttons (fixed markup).
const menuIcons = {
  globe:
    '<circle cx="12" cy="12" r="8.5" fill="none"/><path d="M3.5 12h17M12 3.5c2.3 2.4 3.5 5.2 3.5 8.5s-1.2 6.1-3.5 8.5c-2.3-2.4-3.5-5.2-3.5-8.5s1.2-6.1 3.5-8.5z" fill="none"/>',
  auto: '<circle cx="12" cy="12" r="8" fill="none"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor" stroke="none"/>',
  light:
    '<circle cx="12" cy="12" r="4" fill="none"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8" fill="none"/>',
  dark: '<path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z" fill="none"/>',
};
function menuIcon(name, className) {
  const ns = 'http://www.w3.org/2000/svg';
  const e = document.createElementNS(ns, 'svg');
  e.setAttribute('viewBox', '0 0 24 24');
  e.setAttribute('aria-hidden', 'true');
  e.setAttribute('stroke', 'currentColor');
  e.setAttribute('stroke-width', '1.8');
  e.setAttribute('stroke-linecap', 'round');
  e.setAttribute('stroke-linejoin', 'round');
  if (className) e.setAttribute('class', className);
  e.innerHTML = menuIcons[name];
  return e;
}

/**
 * Closes open sc-menu lists after a choice, on a click outside and on Esc. Once per page; the
 * native apps (Meet, Mic, Translator) carry the same few lines inline.
 */
let menusWired = false;
export function wireMenus() {
  if (menusWired) return;
  menusWired = true;
  document.addEventListener('click', (e) => {
    for (const d of document.querySelectorAll('details.sc-menu[open]'))
      if (!d.contains(e.target) || e.target.closest('.sc-menu-list button')) d.open = false;
  });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    for (const d of document.querySelectorAll('details.sc-menu[open]')) {
      d.open = false;
      d.querySelector('summary')?.focus();
    }
  });
}

/**
 * The language button: a globe and the current code; it opens the list of languages by their own
 * names. It stays the same size however many languages there are.
 * @param {{ lang: string, languages: { code: string, name: string }[], label?: string,
 *           onPick: (code: string) => void }} options
 * @returns {HTMLElement}
 */
export function languageMenu(options) {
  wireMenus();
  const d = el('details', 'sc-menu sc-menu--lang');
  d.setAttribute('translate', 'no');
  const sum = el('summary');
  sum.setAttribute('aria-label', options.label || 'Language');
  sum.title = options.label || 'Language';
  sum.append(menuIcon('globe'), el('span', 'sc-menu-now', options.lang.toUpperCase()));
  const list = el('div', 'sc-menu-list');
  list.setAttribute('role', 'group');
  list.setAttribute('aria-label', options.label || 'Language');
  for (const l of options.languages) {
    const b = el('button', '', l.code.toUpperCase());
    b.type = 'button';
    b.lang = l.code;
    b.title = l.name;
    b.setAttribute('aria-pressed', String(l.code === options.lang));
    b.addEventListener('click', () => {
      if (l.code !== options.lang) options.onPick(l.code);
    });
    list.append(b);
  }
  d.append(sum, list);
  return d;
}

/**
 * The theme button: the icon of the current choice; it opens Auto / Light / Dark. The choice goes
 * on <html data-theme> and in localStorage under key; call it again with another lang to relabel.
 * @param {{ lang?: string, key?: string, onChange?: (theme: string) => void }} options
 * @returns {HTMLElement}
 */
export function themeSwitch(options = {}) {
  wireMenus();
  const words = themeWords[options.lang] || themeWords.en;
  const key = options.key || 'sc.theme';
  const d = el('details', 'sc-menu sc-menu--theme sc-theme');
  const sum = el('summary');
  sum.setAttribute('aria-label', words[0]);
  sum.title = words[0];
  sum.append(menuIcon('auto', 'sc-ic sc-ic-auto'), menuIcon('light', 'sc-ic sc-ic-light'), menuIcon('dark', 'sc-ic sc-ic-dark'));
  const list = el('div', 'sc-menu-list');
  list.setAttribute('role', 'group');
  list.setAttribute('aria-label', words[0]);
  const read = () => {
    try {
      const t = localStorage.getItem(key);
      return t === 'light' || t === 'dark' ? t : 'auto';
    } catch {
      return 'auto';
    }
  };
  const apply = (theme) => {
    if (theme === 'auto') delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = theme;
    for (const b of list.children) b.setAttribute('aria-pressed', String(b.dataset.theme === theme));
  };
  ['auto', 'light', 'dark'].forEach((theme, i) => {
    const b = el('button', '', words[i + 1]);
    b.type = 'button';
    b.dataset.theme = theme;
    b.addEventListener('click', () => {
      try {
        if (theme === 'auto') localStorage.removeItem(key);
        else localStorage.setItem(key, theme);
      } catch {
        /* private mode: this page only */
      }
      apply(theme);
      options.onChange?.(theme);
    });
    list.append(b);
  });
  d.append(sum, list);
  apply(read());
  return d;
}
