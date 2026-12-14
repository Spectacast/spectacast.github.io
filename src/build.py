#!/usr/bin/env python3
"""Builds spectacast.com in English, German, Spanish and Italian.

    pip install markdown
    python3 src/build.py          # writes the pages into the repository root
    python3 src/build.py --check  # also fails on a missing language, a broken link or a missing anchor

Sources, all in this folder:
  home.html           the English body of the home page; home_texts.py holds its translations, and the build
                      stops on an English text without them, so the page cannot go out half translated
  pages/<key>.<lang>.md  pricing and the legal pages, one file per language
  content.py          seller details, plans, prices, VAT
  this file           the shared page frame (header, footer, head tags) and the labels it uses

Every page goes through one frame, so the header, the footer and the buttons are the same everywhere.
LAUNCHED switches the buttons that may only appear at the 1.0 launch (sign in, free trial, downloads).
"""
import html
import pathlib
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

import markdown

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402
import home_texts as T  # noqa: E402
import visuals  # noqa: E402

OUT = HERE.parent
SITE = 'https://spectacast.com'

# Liviu, 19 Nov 2026: pages and docs go live as they are merged; the free trial, downloads and checkout
# appear only on launch day. Until then the header offers "Contact us".
LAUNCHED = False
CONTACT = 'info@spectacast.com'
SIGN_IN = '/account/'
TRIAL = '/account/#signup'  # the free sign-up page of Account (it shows the sign-in until that is on production)

LANGS = ('en', 'de', 'es', 'it')  # English is the source; the order shown in the language menu
NAMES = {'en': 'English', 'de': 'Deutsch', 'es': 'Español', 'it': 'Italiano'}
PAGES = {  # key: path per language
    'home': {'en': '', 'de': 'de/', 'es': 'es/', 'it': 'it/'},
    'pricing': {'en': 'pricing/', 'de': 'de/preise/', 'es': 'es/precios/', 'it': 'it/prezzi/'},
    'terms': {'en': 'terms/', 'de': 'de/agb/', 'es': 'es/terminos/', 'it': 'it/termini/'},
    'refunds': {'en': 'refunds/', 'de': 'de/erstattung/', 'es': 'es/reembolsos/', 'it': 'it/rimborsi/'},
    'privacy': {'en': 'privacy/', 'de': 'de/datenschutz/', 'es': 'es/privacidad/', 'it': 'it/privacy/'},
}
# Product pages live under a folder of their own: /pass and /meet on this domain belong to the apps.
PRODUCTS = ('director', 'meet', 'mic', 'translator', 'pass', 'program')  # Program is part of the Pass plan
PRODUCT_DIR = {'en': 'products/', 'de': 'de/produkte/', 'es': 'es/productos/', 'it': 'it/prodotti/'}
for _p in PRODUCTS:
    PAGES[_p] = {l: f'{d}{_p}/' for l, d in PRODUCT_DIR.items()}
# The docs: a start page, then the guides in the order a new customer needs them. Their sources are
# src/pages/docs-<name>.<lang>.md ('docs' itself is docs.<lang>.md).
DOC_DIR = {'en': 'docs/', 'de': 'de/hilfe/', 'es': 'es/ayuda/', 'it': 'it/guida/'}
DOC_SLUGS = {
    'start': {'en': 'getting-started', 'de': 'erste-schritte', 'es': 'primeros-pasos', 'it': 'primi-passi'},
    'account': {'en': 'account-and-billing', 'de': 'konto-und-abrechnung', 'es': 'cuenta-y-facturacion',
                'it': 'account-e-fatturazione'},
}
# Director's guide is followed by its reference pages: what each tab does, and how to extend it.
DIRECTOR_REFERENCE = tuple(f'docs-director-{n}' for n in ('devices', 'drivers', 'panels', 'rules', 'api'))
DOCS = (('docs', 'docs-start', 'docs-account', 'docs-director') + DIRECTOR_REFERENCE
        + tuple(f'docs-{p}' for p in PRODUCTS if p != 'director'))
PAGES['docs'] = dict(DOC_DIR)
for _d in DOCS[1:]:
    _name = _d[5:]
    PAGES[_d] = {l: f'{d}{DOC_SLUGS.get(_name, {}).get(l, _name)}/' for l, d in DOC_DIR.items()}
PAGES['downloads'] = {'en': 'downloads/', 'de': 'de/downloads/', 'es': 'es/descargas/', 'it': 'it/download/'}
PAGES['contact'] = {'en': 'contact/', 'de': 'de/kontakt/', 'es': 'es/contacto/', 'it': 'it/contatti/'}
PAGES['security'] = {'en': 'security/', 'de': 'de/sicherheit/', 'es': 'es/seguridad/', 'it': 'it/sicurezza/'}
PAGES['developers'] = {'en': 'developers/', 'de': 'de/entwickler/', 'es': 'es/desarrolladores/', 'it': 'it/sviluppatori/'}
# The whole setup on one page, and one page for each kind of visitor (the menu's "Who it's for").
PAGES['how'] = {'en': 'how-it-works/', 'de': 'de/so-funktioniert-es/', 'es': 'es/como-funciona/', 'it': 'it/come-funziona/'}
AUDIENCES = ('for-organisers', 'for-production', 'for-venues', 'for-organisations')
PAGES['for-organisers'] = {'en': 'for/congress-organisers/', 'de': 'de/fuer/kongressveranstalter/',
                           'es': 'es/para/organizadores-de-congresos/', 'it': 'it/per/organizzatori-di-congressi/'}
PAGES['for-production'] = {'en': 'for/av-and-production/', 'de': 'de/fuer/veranstaltungstechnik/',
                           'es': 'es/para/produccion-audiovisual/', 'it': 'it/per/service-audio-video/'}
PAGES['for-venues'] = {'en': 'for/venues/', 'de': 'de/fuer/veranstaltungsorte/', 'es': 'es/para/sedes/', 'it': 'it/per/sedi-congressuali/'}
PAGES['for-organisations'] = {'en': 'for/companies-and-institutions/', 'de': 'de/fuer/unternehmen-und-institutionen/',
                              'es': 'es/para/empresas-e-instituciones/', 'it': 'it/per/aziende-e-istituzioni/'}
# Pages about us and about how we work: a title block, then one row or one card per section.
INFO = ('contact', 'security', 'developers')
# Pages laid out like a product page (title block, then one row per section) that are not a module.
STORY_PAGES = ('how',) + AUDIENCES
# Paths served by other programs behind the same domain: links to them are not checked here.
OTHER_APPS = ('/account', '/pass', '/program', '/meet')

LABELS = {
    'en': {'film': 'Watch the film', 'film_title': 'Spectacast in 39 seconds', 'close': 'Close', 'demo': 'Ask for a demo', 'cta_title': 'Planning a hybrid event?', 'prelaunch': 'Version 1.0 is not on sale yet. Until launch day we set Spectacast up with you.', 'cta_text': 'Tell us how many halls you have and what they need to do. We will show you Spectacast on a setup like yours.', 'foot_tag': 'Live hybrid events, from one control room.', 'f_resources': 'Resources', 'f_legal': 'Legal', 'f_contact': 'Contact', 'guide': 'Read the guide', 'others': 'The other modules', 
           'overview': 'Overview', 'docs': 'Docs', 'downloads': 'Downloads', 'guides': 'Guides', 'files': 'The installers are on your account page, under Downloads: sign in, download, and the installer activates the PC with one click in your browser.', 'getFiles': 'Sign in to download', 'soon': 'Downloads open on launch day of version 1.0. Until then, write to us and we set up Spectacast with you.',
           'developers': 'Developers', 'security': 'Security and data', 'terms': 'Terms', 'refunds': 'Refund Policy', 'privacy': 'Privacy', 'pricing': 'Pricing',
           'product': 'Product', 'contact': 'Contact us', 'signin': 'Sign in', 'trial': 'Start free trial',
           'menu': 'Main menu', 'plans': 'Included in', 'see_pricing': 'See pricing', 'more': 'More about', 'products': 'Products', 'langs': 'Language',
           'draft': 'Draft: the highlighted parts are still to be filled in.'},
    'de': {'film': 'Film ansehen', 'film_title': 'Spectacast in 39 Sekunden', 'close': 'Schließen', 'demo': 'Demo anfragen', 'cta_title': 'Sie planen eine hybride Veranstaltung?', 'prelaunch': 'Version 1.0 ist noch nicht im Verkauf. Bis zum Erscheinungstag richten wir Spectacast gemeinsam mit Ihnen ein.', 'cta_text': 'Sagen Sie uns, wie viele Säle Sie haben und was sie leisten sollen. Wir zeigen Ihnen Spectacast an einem Aufbau wie Ihrem.', 'foot_tag': 'Hybride Live-Veranstaltungen, aus einer Regie.', 'f_resources': 'Ressourcen', 'f_legal': 'Rechtliches', 'f_contact': 'Kontakt', 'guide': 'Zur Anleitung', 'others': 'Die anderen Module', 
           'overview': 'Überblick', 'docs': 'Hilfe', 'downloads': 'Downloads', 'guides': 'Anleitungen', 'files': 'Die Installationsprogramme liegen auf Ihrer Kontoseite unter Downloads: Melden Sie sich an, laden Sie herunter, und das Installationsprogramm aktiviert den PC mit einem Klick im Browser.', 'getFiles': 'Anmelden und herunterladen', 'soon': 'Die Downloads stehen ab dem Erscheinungstag von Version 1.0 bereit. Bis dahin schreiben Sie uns, und wir richten Spectacast mit Ihnen ein.',
           'developers': 'Entwickler', 'security': 'Sicherheit und Daten', 'terms': 'AGB', 'refunds': 'Erstattungen', 'privacy': 'Datenschutz', 'pricing': 'Preise',
           'product': 'Produkt', 'contact': 'Kontakt', 'signin': 'Anmelden', 'trial': 'Kostenlos testen',
           'menu': 'Hauptmenü', 'plans': 'Enthalten in', 'see_pricing': 'Preise ansehen', 'more': 'Mehr über', 'products': 'Produkte', 'langs': 'Sprache',
           'draft': 'Entwurf: Die markierten Stellen sind noch zu ergänzen.'},
    'es': {'film': 'Ver el vídeo', 'film_title': 'Spectacast en 39 segundos', 'close': 'Cerrar', 'demo': 'Pide una demo', 'cta_title': '¿Preparas un evento híbrido?', 'prelaunch': 'La versión 1.0 aún no está a la venta. Hasta el día del lanzamiento configuramos Spectacast contigo.', 'cta_text': 'Cuéntanos cuántas salas tienes y qué deben hacer. Te enseñamos Spectacast en un montaje como el tuyo.', 'foot_tag': 'Eventos híbridos en directo, desde una sola sala de control.', 'f_resources': 'Recursos', 'f_legal': 'Legal', 'f_contact': 'Contacto', 'guide': 'Leer la guía', 'others': 'Los otros módulos', 
           'overview': 'Resumen', 'docs': 'Ayuda', 'downloads': 'Descargas', 'guides': 'Guías', 'files': 'Los instaladores están en la página de tu cuenta, en Descargas: inicia sesión, descarga, y el instalador activa el PC con un clic en el navegador.', 'getFiles': 'Inicia sesión para descargar', 'soon': 'Las descargas se abren el día del lanzamiento de la versión 1.0. Hasta entonces, escríbenos y configuramos Spectacast contigo.',
           'developers': 'Desarrolladores', 'security': 'Seguridad y datos', 'terms': 'Términos', 'refunds': 'Reembolsos', 'privacy': 'Privacidad', 'pricing': 'Precios',
           'product': 'Producto', 'contact': 'Contacto', 'signin': 'Iniciar sesión', 'trial': 'Prueba gratis',
           'menu': 'Menú principal', 'plans': 'Incluido en', 'see_pricing': 'Ver precios', 'more': 'Más sobre', 'products': 'Productos', 'langs': 'Idioma',
           'draft': 'Borrador: las partes resaltadas aún están por completar.'},
    'it': {'film': 'Guarda il video', 'film_title': 'Spectacast in 39 secondi', 'close': 'Chiudi', 'demo': 'Chiedi una demo', 'cta_title': 'Stai preparando un evento ibrido?', 'prelaunch': 'La versione 1.0 non è ancora in vendita. Fino al giorno del lancio configuriamo Spectacast insieme a te.', 'cta_text': 'Dicci quante sale hai e cosa devono fare. Ti mostriamo Spectacast su un allestimento come il tuo.', 'foot_tag': "Eventi ibridi dal vivo, da un'unica regia.", 'f_resources': 'Risorse', 'f_legal': 'Note legali', 'f_contact': 'Contatti', 'guide': 'Leggi la guida', 'others': 'Gli altri moduli', 
           'overview': 'Panoramica', 'docs': 'Guida', 'downloads': 'Download', 'guides': 'Guide', 'files': 'I programmi di installazione sono nella pagina del tuo account, in Download: accedi, scarica, e il programma di installazione attiva il PC con un clic nel browser.', 'getFiles': 'Accedi per scaricare', 'soon': 'I download saranno disponibili dal giorno del lancio della versione 1.0. Fino ad allora scrivici e configuriamo Spectacast insieme.',
           'developers': 'Sviluppatori', 'security': 'Sicurezza e dati', 'terms': 'Termini', 'refunds': 'Rimborsi', 'privacy': 'Privacy', 'pricing': 'Prezzi',
           'product': 'Prodotto', 'contact': 'Contattaci', 'signin': 'Accedi', 'trial': 'Prova gratis',
           'menu': 'Menu principale', 'plans': 'Incluso in', 'see_pricing': 'Vedi i prezzi', 'more': 'Scopri', 'products': 'Prodotti', 'langs': 'Lingua',
           'draft': 'Bozza: le parti evidenziate sono ancora da completare.'},
}
# The menu, the new pages' names with their one line, and the home page's row of plans.
MENU = {
    'en': {
        'docs_menu': 'Help',
        'for': "Who it's for",
        'how': 'How it works',
        'how_sub': 'The whole setup in one picture',
        'burger': 'Menu',
        'see_how': 'See how it works',
        'lang_now': 'Language: English',
        'for-organisers': ('Congress organisers', 'Remote faculty, translation, attendance and certificates'),
        'for-production': ('AV and production teams', 'Every hall from one desk, with the equipment you already use'),
        'for-venues': ('Venues', 'Halls that are ready for hybrid events all year'),
        'for-organisations': ('Companies and institutions', 'Town halls, lectures, assemblies and trainings'),
        'plan_from': 'from',
        'compare': 'Compare the plans',
        'per_hall_event': 'per hall and event',
        'per_hall_year': 'per hall and year',
        'modules': 'The modules',
        'fit': 'Plans that fit',
    },
    'de': {
        'docs_menu': 'Hilfe',
        'for': 'Für wen',
        'how': 'So funktioniert es',
        'how_sub': 'Der ganze Aufbau in einem Bild',
        'burger': 'Menü',
        'see_how': 'So funktioniert es',
        'lang_now': 'Sprache: Deutsch',
        'for-organisers': ('Kongressveranstalter', 'Zugeschaltete Vortragende, Übersetzung, Anwesenheit und Bescheinigungen'),
        'for-production': ('AV- und Produktionsteams', 'Alle Säle von einem Platz aus, mit der Technik, die Sie schon haben'),
        'for-venues': ('Locations', 'Säle, die das ganze Jahr für hybride Veranstaltungen bereit sind'),
        'for-organisations': ('Unternehmen und Institutionen', 'Town Halls, Vorlesungen, Versammlungen und Schulungen'),
        'plan_from': 'ab',
        'compare': 'Pläne vergleichen',
        'per_hall_event': 'pro Saal und Event',
        'per_hall_year': 'pro Saal und Jahr',
        'modules': 'Die Module',
        'fit': 'Passende Pläne',
    },
    'es': {
        'docs_menu': 'Ayuda',
        'for': 'Para quién',
        'how': 'Cómo funciona',
        'how_sub': 'Todo el montaje en una sola imagen',
        'burger': 'Menú',
        'see_how': 'Ver cómo funciona',
        'lang_now': 'Idioma: español',
        'for-organisers': ('Organizadores de congresos', 'Ponentes remotos, traducción, asistencia y certificados'),
        'for-production': ('Audiovisuales y producción', 'Todas las salas desde un solo puesto, con el equipo que ya tienes'),
        'for-venues': ('Sedes y recintos', 'Salas listas todo el año para eventos híbridos'),
        'for-organisations': ('Empresas e instituciones', 'Reuniones de empresa, clases, asambleas y formaciones'),
        'plan_from': 'desde',
        'compare': 'Comparar los planes',
        'per_hall_event': 'por sala y evento',
        'per_hall_year': 'por sala y año',
        'modules': 'Los módulos',
        'fit': 'Planes que encajan',
    },
    'it': {
        'docs_menu': 'Guida',
        'for': 'Per chi',
        'how': 'Come funziona',
        'how_sub': "Tutto l'allestimento in una sola immagine",
        'burger': 'Menu',
        'see_how': 'Guarda come funziona',
        'lang_now': 'Lingua: italiano',
        'for-organisers': ('Organizzatori di congressi', 'Relatori remoti, traduzione, presenze e attestati'),
        'for-production': ('Service audio-video e produzione', 'Tutte le sale da una sola postazione, con le attrezzature che hai già'),
        'for-venues': ('Sedi congressuali', "Sale pronte tutto l'anno per eventi ibridi"),
        'for-organisations': ('Aziende e istituzioni', 'Convention aziendali, lezioni, assemblee e corsi'),
        'plan_from': 'da',
        'compare': 'Confronta i piani',
        'per_hall_event': 'per sala ed evento',
        'per_hall_year': 'per sala e anno',
        'modules': 'I moduli',
        'fit': 'Piani adatti',
    },
}
for _l, _m in MENU.items():
    LABELS[_l].update(_m)
TRADEMARKS = ('Zoom is a trademark of Zoom Communications, Inc. NDI is a registered trademark of Vizrt NDI AB. '
              'OBS Studio is a project of the OBS Project.')
DATE = {'en': '18 November 2026', 'de': '18. November 2026', 'es': '18 de noviembre de 2026', 'it': '18 novembre 2026'}
# A legal page changed after that day carries its own date.
DATE_OF = {'privacy': {'en': '14 December 2026', 'de': '14. Dezember 2026', 'es': '14 de diciembre de 2026', 'it': '14 dicembre 2026'}}

MARK_SVG = ('<svg viewBox="140 80 250 340" aria-hidden="true"><path d="M290 116 H252 A68 68 0 0 0 252 252 H260 '
            'A68 68 0 0 1 260 388 H196" fill="none" stroke="currentColor" stroke-width="56" stroke-linecap="round" '
            'stroke-linejoin="round"/><circle cx="356" cy="116" r="27" fill="#ff3b30"/></svg>')


# ---------- money ----------

def euro(lang, amount, places):
    """An amount written the way the language writes money: € 1,428.00 / 1.428,00 € / € 1.428,00."""
    s = f'{amount:,.{places}f}'
    if lang != 'en':
        s = s.replace(',', ' ').replace('.', ',').replace(' ', '.')
    return f'{s} €' if lang in ('de', 'es') else f'€ {s}'


def gross(lang, net, places=2):
    q = Decimal(1).scaleb(-places)
    return (Decimal(net) * (100 + C.VAT[lang]) / 100).quantize(q, ROUND_HALF_UP)


def money(lang, name):
    """Yearly and event price of a plan before VAT, and the same two with the example VAT."""
    return [(euro(lang, x, 0), euro(lang, gross(lang, x), 2)) for x in C.PRICES[name]]


def mark(s):
    """[text] (not followed by '(') -> highlighted placeholder."""
    return re.sub(r'\[([^\]\[]+)\](?!\()', r'<mark class="todo">\1</mark>', s)


# ---------- frame ----------

def url(lang, key):
    return '/' + PAGES[key][lang]


def alternates(key):
    out = [f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(l, key)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", key)}">')
    return '\n'.join(out)


def header(lang, key):
    """The header: on a wide window a menu with two lists (the product, who it is for), on a narrow one a single
    button that opens everything. The lists open on hover and on keyboard focus; site.js adds click and Escape."""
    l = LABELS[lang]

    def cur(*keys):
        return ' aria-current="page"' if key in keys else ''

    def item(k, title, text, lead=''):
        return (f'<a class="m-item{lead}" href="{url(lang, k)}"{cur(k)}><b>{title}</b>'
                f'<span>{html.escape(text, quote=False)}</span></a>')
    product = [item('how', l['how'], l['how_sub'], ' m-lead')] + [
        item(p, f'<i>Spectacast</i> {p.capitalize()}', tagline(lang, p)) for p in PRODUCTS]
    whom = [item(k, html.escape(l[k][0], quote=False), l[k][1]) for k in AUDIENCES]
    in_product = ' aria-current="true"' if key in PRODUCTS + ('how',) else ''
    in_for = ' aria-current="true"' if key in AUDIENCES else ''
    nav = (f'<div class="menu"><a class="menu-btn" href="{url(lang, "how")}" aria-expanded="false"{in_product}>{l["product"]}</a>'
           f'<div class="menu-panel two">{"".join(product)}</div></div>'
           f'<div class="menu"><a class="menu-btn" href="{url(lang, "home")}#for" aria-expanded="false"{in_for}>{l["for"]}</a>'
           f'<div class="menu-panel">{"".join(whom)}</div></div>'
           f'<a href="{url(lang, "pricing")}"{cur("pricing")}>{l["pricing"]}</a>'
           f'<a href="{url(lang, "docs")}"{" aria-current=" + chr(34) + "true" + chr(34) if key in DOCS else ""}>{l["docs_menu"]}</a>')
    lang_links = ''.join(
        f'<a class="m-lang" href="{url(x, key)}" hreflang="{x}" lang="{x}"{" aria-current=" + chr(34) + "true" + chr(34) if x == lang else ""}>{NAMES[x]}</a>'
        for x in LANGS)
    langs = (f'<div class="menu langs"><a class="menu-btn" href="#languages" aria-expanded="false" '
             f'aria-label="{lang.upper()}, {l["lang_now"]}">{lang.upper()}</a><div class="menu-panel">{lang_links}</div></div>')
    if LAUNCHED:
        cta = (f'<a class="signin" href="{SIGN_IN}">{l["signin"]}</a>'
               f'<a class="sc-btn sc-btn--primary" href="{TRIAL}">{l["trial"]}</a>')
    else:
        cta = f'<a class="sc-btn sc-btn--primary" href="{url(lang, "contact")}"{cur("contact")}>{l["contact"]}</a>'
    sheet = (f'<p>{l["product"]}</p>{"".join(product)}<p>{l["for"]}</p>{"".join(whom)}'
             f'<a class="m-plain" href="{url(lang, "pricing")}"{cur("pricing")}>{l["pricing"]}</a>'
             f'<a class="m-plain" href="{url(lang, "docs")}">{l["docs_menu"]}</a>'
             f'<a class="m-plain" href="{url(lang, "contact")}"{cur("contact")}>{l["contact"]}</a>'
             f'<div class="m-langs">{lang_links}</div>')
    return f'''<header class="site-head">
    <a class="brand" href="{url(lang, 'home')}">{MARK_SVG}spectacast</a>
    <nav class="main-nav" aria-label="{l['menu']}">{nav}</nav>
    {langs}
    <div class="cta">{cta}</div>
    <details class="burger"><summary aria-label="{l['burger']}"><span class="burger-icon" aria-hidden="true"></span><span class="burger-word">{l['burger']}</span></summary>
      <nav class="sheet" aria-label="{l['burger']}">{sheet}</nav></details>
  </header>'''


# One plain line per module, as on the home page: what it gives you, not how it does it.
TAGLINES = {'director': 'Every hall on one screen', 'meet': 'Remote speakers on screen', 'mic': 'Phones as microphones',
            'translator': 'Live translation', 'pass': 'Badges and attendance',
            'program': 'Congress program and timing'}
SUPPORT = 'support@spectacast.com'
# Pages that end with the invitation to get in touch: the ones a buyer reads, not the manuals or the legal texts.
SELLING = ('home', 'pricing', 'developers') + PRODUCTS + STORY_PAGES


def tagline(lang, product):
    t = TAGLINES[product]
    return t if lang == 'en' else T.BODY[t][lang]


FILM_SECONDS = 39   # the overview film (tools/film): its length, said on the button


def film_button(lang):
    """Opens the overview film in a box over the page (site.js); without the script it is a link to the film itself."""
    return (f'<a class="film-btn" href="/img/film/overview-{lang}.mp4" data-film><i aria-hidden="true"></i>'
            f'{LABELS[lang]["film"]} <small>{FILM_SECONDS} s</small></a>')


def film_box(lang):
    l = LABELS[lang]
    for ext in ('mp4', 'webp'):
        if not (OUT / 'img' / 'film' / f'overview-{lang}.{ext}').is_file():
            raise SystemExit(f'img/film/overview-{lang}.{ext} is missing: record it with tools/film')
    return (f'\n<dialog class="film-box" aria-label="{l["film_title"]}">'
            f'<form method="dialog"><button class="film-x" aria-label="{l["close"]}">×</button></form>'
            f'<video controls playsinline preload="none" poster="/img/film/overview-{lang}.webp" width="1600" height="900" aria-label="{l["film_title"]}">'
            f'<source src="/img/film/overview-{lang}.mp4" type="video/mp4"></video></dialog>')


def cta_buttons(lang, pricing=True, how=False):
    """The buttons that invite a visitor in: before the launch, to write to us; from launch day, to start the trial.
    Beside it the way to the prices, or (on the home page) to the page that explains the whole setup."""
    l = LABELS[lang]
    if LAUNCHED:
        first = f'<a class="sc-btn sc-btn--primary" href="{TRIAL}">{l["trial"]}</a>'
    else:
        first = f'<a class="sc-btn sc-btn--primary" href="{url(lang, "contact")}">{l["demo"]}</a>'
    if how:
        return first + f'<a class="sc-btn" href="{url(lang, "how")}">{l["see_how"]}</a>' + film_button(lang)
    return first + (f'<a class="sc-btn" href="{url(lang, "pricing")}">{l["see_pricing"]}</a>' if pricing else '')


def closing(lang, key):
    l = LABELS[lang]
    note = '' if LAUNCHED else f'\n      <p class="prelaunch">{l["prelaunch"]}</p>'
    return f'''<aside class="closing" data-surface="console">
    <div>
      <h2>{l['cta_title']}</h2>
      <p>{l['cta_text']}</p>
    </div>
    <div class="closing-act">
      <div class="cta-row">{cta_buttons(lang, key != 'pricing')}</div>
      <p><a href="mailto:{CONTACT}">{CONTACT}</a></p>{note}
    </div>
  </aside>
  '''


def footer(lang, key):
    l = LABELS[lang]

    def col(title, links):
        items = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in links)
        return f'<div><p class="foot-title">{title}</p><ul>{items}</ul></div>'
    cols = [
        col(l['products'], [(url(lang, 'how'), l['how'])] + [(url(lang, p), p.capitalize()) for p in PRODUCTS]),
        col(l['for'], [(url(lang, k), l[k][0]) for k in AUDIENCES]),
        col(l['f_resources'], [(url(lang, k), l[k]) for k in ('pricing', 'docs', 'developers', 'downloads', 'security')]),
        col(l['f_legal'], [(url(lang, k), l[k]) for k in ('terms', 'refunds', 'privacy')]),
        col(l['f_contact'], [(url(lang, 'contact'), l['contact']), (f'mailto:{CONTACT}', CONTACT), (f'mailto:{SUPPORT}', SUPPORT)]),
    ]
    langs = ' · '.join(NAMES[x] if x == lang else f'<a href="{url(x, key)}" hreflang="{x}" lang="{x}">{NAMES[x]}</a>'
                       for x in LANGS)
    seller = mark(C.VALUES[lang]['SELLER'])
    marks = TRADEMARKS if lang == 'en' else T.BODY[TRADEMARKS][lang]
    return f'''{closing(lang, key) if key in SELLING else ''}<footer class="site-foot">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand" href="{url(lang, 'home')}">{MARK_SVG}spectacast</a>
        <p>{l['foot_tag']}</p>
      </div>
      {''.join(cols)}
    </div>
    <div class="foot-base">
      <p>© 2026 {seller} · spectacast.com</p>
      <p id="languages">{langs}</p>
    </div>
    <p class="marks">{html.escape(marks, quote=False)}</p>
  </footer>'''


def og_image(body):
    """The page's first picture (a screenshot, or a loop's still) as a 1200 x 630 JPEG for link previews
    (some sites do not read WebP)."""
    m = re.search(r'(?:src|poster)="/img/(screens|loops|closeups)/([\w-]+)\.webp"', body)
    if not m:
        return SITE + '/brand/lockup-light.png'
    from PIL import Image
    folder, name = m.groups()
    out = OUT / 'img' / 'og' / f'{name}.jpg'
    if not out.is_file():
        out.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(OUT / 'img' / folder / f'{name}.webp').convert('RGB')
        w = im.width
        if im.height * 1200 >= w * 630:   # tall enough: its top
            im = im.crop((0, 0, w, round(w * 630 / 1200))).resize((1200, 630), Image.LANCZOS)
        else:                             # a wide strip: whole, in the middle of its own background
            strip = im.resize((1200, round(im.height * 1200 / w)), Image.LANCZOS)
            im = Image.new('RGB', (1200, 630), strip.getpixel((2, 2)))
            im.paste(strip, (0, (630 - strip.height) // 2))
        im.save(out, 'JPEG', quality=85, optimize=True, progressive=True)
    return f'{SITE}/img/og/{name}.jpg'


SKIP = {'en': 'Skip to content', 'de': 'Zum Inhalt springen', 'es': 'Saltar al contenido', 'it': 'Vai al contenuto'}


def frame(lang, key, title, description, body, main_class):
    """A whole page: head tags, header, the page's own body and the footer."""
    full_title = title if key == 'home' or title.startswith('Spectacast') else f'{title} · Spectacast'
    d = html.escape(description)
    # One small script: it pauses and plays what moves, and opens the menus on a click.
    script = '\n<script src="/site.js" defer></script>'
    return f'''<!doctype html>
<html lang="{lang}" class="sc">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title, quote=False)}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{SITE}{url(lang, key)}">
{alternates(key)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Spectacast">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}{url(lang, key)}">
<meta property="og:image" content="{og_image(body)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/design/spectacast.css">
<link rel="stylesheet" href="/site.css">{script}
</head>
<body>
<a class="skip" href="#main">{SKIP[lang]}</a>
<div class="wrap">
  {header(lang, key)}
  <main id="main" class="{main_class}">
{body}
  </main>{film_box(lang) if 'data-film' in body else ''}
  {footer(lang, key)}
</div>
</body>
</html>
'''


# ---------- pages from Markdown ----------

# The pricing page's helper: what you need, and the plan that holds it; then what a hall is, since every price is per hall.
PICK = {
    'en': ('Which plan?', (('Badges, doors and attendance only', 'Pass'),
                           ('A control room for your halls, without the online meeting', 'Director'),
                           ('Hybrid halls: remote speakers on screen and phones as microphones', 'Show'),
                           ('All of it, with live translation and Pass', 'Complete')),
           'What is a hall?', 'One room with its own hall PC. For Pass, you count doors instead. One control-room PC is included in every plan.'),
    'de': ('Welcher Plan?', (('Nur Badges, Einlass und Anwesenheit', 'Pass'),
                             ('Eine Regie für Ihre Säle, ohne Online-Meeting', 'Director'),
                             ('Hybride Säle: zugeschaltete Vortragende auf der Leinwand und Telefone als Mikrofone', 'Show'),
                             ('Alles, mit Live-Übersetzung und Pass', 'Complete')),
           'Was ist ein Saal?', 'Ein Raum mit eigenem Saal-PC. Bei Pass zählen stattdessen die Eingänge. Ein Regie-PC ist in jedem Plan enthalten.'),
    'es': ('¿Qué plan?', (('Solo acreditaciones, accesos y asistencia', 'Pass'),
                          ('Una sala de control para tus salas, sin la reunión en línea', 'Director'),
                          ('Salas híbridas: ponentes remotos en pantalla y teléfonos como micrófonos', 'Show'),
                          ('Todo, con traducción en directo y Pass', 'Complete')),
           '¿Qué es una sala?', 'Un espacio con su propio PC de sala. En Pass se cuentan las puertas. Un PC de control está incluido en todos los planes.'),
    'it': ('Quale piano?', (('Solo badge, ingressi e presenze', 'Pass'),
                            ('Una regia per le tue sale, senza la riunione online', 'Director'),
                            ('Sale ibride: relatori remoti sullo schermo e telefoni come microfoni', 'Show'),
                            ('Tutto, con traduzione simultanea e Pass', 'Complete')),
           "Che cos'è una sala?", 'Un ambiente con il proprio PC di sala. Per Pass si contano invece gli ingressi. Un PC di regia è incluso in ogni piano.'),
}


def plans_html(lang):
    p, l = C.PLANS[lang], LABELS[lang]
    title, rows, hall_q, hall_a = PICK[lang]
    picks = ''.join(f'<a href="#plan-{name.lower()}"><span>{html.escape(need, quote=False)}</span>'
                    f'<b><i>Spectacast</i> {name}</b><em>{l["plan_from"]} {money(lang, name)[1][0]} →</em></a>' for need, name in rows)
    note = '' if LAUNCHED else f'\n  <p class="hall-note">{l["prelaunch"]}</p>'
    if LAUNCHED:
        button = f'<a class="sc-btn" href="{TRIAL}">{l["trial"]}</a>'
    else:
        button = f'<a class="sc-btn" href="{url(lang, "contact")}">{l["contact"]}</a>'
    out = [f'''<section class="pick" aria-labelledby="pick-title">
  <h2 id="pick-title">{title}</h2>
  <p class="pick-sub">{l['pricing']} {l['per_hall_event']}{C.NET[lang].rstrip('.')}.</p>
  <div class="pick-rows">{picks}</div>
  <p class="hall-note"><b>{hall_q}</b> {hall_a}</p>{note}
</section>
<div class="billing" role="radiogroup" aria-label="{p['from']}">
  <input type="radio" name="billing" id="b-event" checked><label for="b-event">{p['event']}</label>
  <input type="radio" name="billing" id="b-year"><label for="b-year">{p['year']}</label>
</div>
<div class="plans">''']
    for name, what, mods, feats in p['plans']:
        (year, year_vat), (event, event_vat) = money(lang, name)
        vat = C.VAT_LINE[lang]
        lis = ''.join(f'<li>{mark(html.escape(f))}</li>' for f in feats)
        out.append(f'''  <article class="plan" id="plan-{name.lower()}">
    <h3><span>Spectacast</span> {name}</h3>
    <p class="what">{what}</p>
    <p class="mods">{mods}</p>
    <div class="price">
      <p class="p-year"><b>{mark(year)}</b> {p['per_year']}{C.NET[lang]}<span class="vat">{vat.format(year_vat)}</span></p>
      <p class="p-event"><b>{mark(event)}</b> {mark(p['per_event'])}{C.NET[lang]}<span class="vat">{vat.format(event_vat)}</span></p>
    </div>
    <ul>{lis}</ul>
    <p class="plan-act">{button}</p>
  </article>''')
    out.append('</div>')
    return '\n'.join(out)


def plans_row(lang):
    """The four plans in one row, each with its event price and its yearly price, leading to the pricing page."""
    l, p = LABELS[lang], C.PLANS[lang]
    net = C.NET[lang].lstrip(', ')
    net = net[0].upper() + net[1:] + ('' if net.endswith('.') else '.')
    cards = []
    for name, what, mods, _ in p['plans']:
        (year, year_vat), (event, event_vat) = money(lang, name)
        cards.append(f'''<a class="pl" href="{url(lang, 'pricing')}">
        <b><span>Spectacast</span> {name}</b>
        <span class="pl-what">{html.escape(what, quote=False)}</span>
        <span class="pl-mods">{html.escape(mods, quote=False)}</span>
        <span class="pl-price"><small>{l['plan_from']}</small><em>{event}</em><small>{l['per_hall_event']}</small></span>
        <span class="pl-year">{year} {l['per_hall_year']}</span>
        <span class="pl-vat">{net} {text_of(C.VAT_LINE[lang].format(event_vat + ' / ' + year_vat))}</span>
      </a>''')
    return (f'<div class="pl-row">{"".join(cards)}</div>\n'
            f'    <p class="more"><a href="{url(lang, "pricing")}">{l["compare"]} →</a></p>')


def text_of(fragment):
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', fragment))).strip()


IMG = OUT / 'img' / 'screens'


def shot(lang, name, alt, cls=''):
    """A screenshot: the page's language when there is one, and the dark one in dark mode when there is one."""
    def have(n):
        return (IMG / f'{n}.webp').is_file()
    base = next((n for n in (f'{name}-{lang}', f'{name}-en', f'{name}-light', name) if have(n)), None)
    if base is None:
        raise SystemExit(f'no screenshot img/screens/{name}*.webp')
    dark = base[:-6] + '-dark' if base.endswith('-light') and have(base[:-6] + '-dark') else None
    from PIL import Image  # only for the size, so the page does not jump while images load
    w, h = Image.open(IMG / f'{base}.webp').size
    img = f'<img src="/img/screens/{base}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy">'
    if dark:
        img = f'<picture><source srcset="/img/screens/{dark}.webp" media="(prefers-color-scheme: dark)">{img}</picture>'
    return f'\n<figure class="shot {cls}">{img}</figure>\n'


def product_blocks(lang, md):
    """{{shot:name|alt}}, {{phone:name|alt}}, {{plans:A,B}} and {{cta}} in a product page's Markdown."""
    l = LABELS[lang]
    md = re.sub(r'\{\{shot:([\w-]+)\|([^}]+)\}\}', lambda m: shot(lang, m.group(1), m.group(2)), md)
    # A screenshot before the first heading is above the fold: the browser should not wait with it.
    top, sep, rest = md.partition('\n## ')
    md = top.replace(' loading="lazy"', '', 1) + sep + rest
    md = re.sub(r'\{\{phone:([\w-]+)\|([^}]+)\}\}', lambda m: shot(lang, m.group(1), m.group(2), 'phone'), md)
    md = re.sub(r'\{\{story:([\w-]+)(?:\|([^}]+))?\}\}', lambda m: visuals.story(lang, m.group(1), m.group(2)), md)
    md = md.replace('{{venue}}', '\n' + visuals.venue(lang) + '\n')
    def loop(m):
        parts = m.group(1).split('|')
        if len(parts) != 3:
            raise SystemExit(f'{{{{loop:{m.group(1)[:40]}…}}}} needs a name, a caption and a description, with | between them')
        return visuals.loop(lang, *parts)
    md = re.sub(r'\{\{loop:([^}]+)\}\}', loop, md)

    def closeup(m):
        name, alt, *legend = m.group(1).split('|')
        return visuals.closeup(lang, name, alt, legend)
    md = re.sub(r'\{\{closeup:([^}]+)\}\}', closeup, md)

    def plans(m):
        names = [n.strip() for n in m.group(1).split(',')]
        chips = ''.join(f'<span>Spectacast {n}</span>' for n in names)
        return (f'\n<div class="in-plans"><b>{l["plans"]}</b>{chips}'
                f'<a href="{url(lang, "pricing")}">{l["see_pricing"]} →</a></div>\n')
    md = re.sub(r'\{\{plans:([^}]+)\}\}', plans, md)
    # On an audience page the same row names the plans that fit, not the plans a module is part of.
    md = re.sub(r'\{\{fit:([^}]+)\}\}', lambda m: plans(m).replace(f'<b>{l["plans"]}</b>', f'<b>{l["fit"]}</b>'), md)
    cta = cta_buttons(lang) + film_button(lang)
    return md.replace('{{cta}}', f'\n<div class="cta-row">{cta}</div>\n')


def doc_title(lang, key):
    if key == 'docs':
        return LABELS[lang]['overview']
    first = (HERE / 'pages' / f'{key}.{lang}.md').read_text().split('\n', 1)[0]
    return first.lstrip('# ').strip()


def doc_nav(lang, key):
    """The list of docs beside each docs page, the current one marked."""
    items = []
    for k in DOCS:
        cur = ' aria-current="page"' if k == key else ''
        sub = ' class="sub"' if k in DIRECTOR_REFERENCE else ''
        items.append(f'<li{sub}><a href="{url(lang, k)}"{cur}>{html.escape(doc_title(lang, k), quote=False)}</a></li>')
    return (f'<nav class="doc-nav" aria-label="{LABELS[lang]["docs"]}">'
            f'<p>{LABELS[lang]["docs"]}</p><ul>{"".join(items)}</ul></nav>')


def downloads_block(lang):
    """Before the launch, the downloads say when they open; on launch day the table of files appears."""
    l = LABELS[lang]
    if not LAUNCHED:
        return (f'\n<div class="notice"><p>{l["soon"]}</p>'
                f'<p><a class="sc-btn sc-btn--primary" href="{url(lang, "contact")}">{l["contact"]}</a></p></div>\n')
    # Launch day: the files are on the account page (Downloads, for anyone signed in), not here.
    return (f'\n<div class="notice"><p>{l["files"]}</p>'
            f'<p><a class="sc-btn sc-btn--primary" href="{SIGN_IN}">{l["getFiles"]}</a></p></div>\n')


def product_layout(lang, key, body):
    """A product page as a title block, then one row per section: its heading beside its text, its screenshots
    across the page; then the plans, the guide and the other modules."""
    l = LABELS[lang]
    plans = re.search(r'<div class="in-plans">.*?</div>', body, re.S)
    if plans:
        body = body.replace(plans.group(0), '')
    head, *parts = re.split(r'(?=<h2>)', body)
    rows = []
    for part in parts:
        h2, rest = re.match(r'(<h2>.*?</h2>)(.*)', part, re.S).groups()
        wide = re.findall(r'<figure class="(?:shot ?|viz[^"]*)"[^>]*>.*?</figure>', rest, re.S)
        for f in wide:
            rest = rest.replace(f, '')
        rows.append(f'<section class="p-row">\n{h2}\n<div class="p-text">{rest.strip()}</div>\n{"".join(wide)}\n</section>')
    # The How it works page and the audience pages share this layout: under them stand the modules, or the
    # other audiences.
    guide = (f'<a class="guide-link" href="{url(lang, "docs-" + key)}">{l["guide"]} →</a>') if key in PRODUCTS else ''
    plans_html_ = plans.group(0).replace('</div>', guide + '</div>') if plans else ''
    if key in AUDIENCES:
        head = f'<p class="eyebrow">{l["for"]} · {html.escape(l[key][0], quote=False)}</p>\n' + head
        title = l['for']
        others = ''.join(f'<a href="{url(lang, k)}"><b>{html.escape(l[k][0], quote=False)}</b>{html.escape(l[k][1], quote=False)}</a>'
                         for k in AUDIENCES if k != key)
    else:
        if key == 'how':
            head = f'<p class="eyebrow">{l["product"]}</p>\n' + head
        title = l['others'] if key in PRODUCTS else l['modules']
        others = ''.join(
            f'<a href="{url(lang, p)}"><b><span>Spectacast</span> {p.capitalize()}</b>{html.escape(tagline(lang, p), quote=False)}</a>'
            for p in PRODUCTS if p != key)
    return (f'<header class="p-hero">\n{head.strip()}\n</header>\n' + '\n'.join(rows) + '\n' + plans_html_
            + f'\n<nav class="others" aria-label="{title}"><h2>{title}</h2><div>{others}</div></nav>')


def info_layout(lang, key, body):
    """Contact and Security: the title block, then the sections as cards (Contact) or as rows with the heading
    beside the text (Security)."""
    head, *parts = re.split(r'(?=<h2>)', body)
    out = []
    for part in parts:
        h2, rest = re.match(r'(<h2>.*?</h2>)(.*)', part, re.S).groups()
        if key == 'contact':
            out.append(f'<section class="c-card">\n{h2}\n{rest.strip()}\n</section>')
        else:
            out.append(f'<section class="p-row">\n{h2}\n<div class="p-text">{rest.strip()}</div>\n</section>')
    rows = '\n'.join(out)
    if key == 'contact':
        rows = f'{contact_form(lang)}\n<div class="c-grid">\n{rows}\n</div>'
    return f'<header class="p-hero">\n{head.strip()}\n</header>\n{rows}'


# The contact form (the Contact page): site.js sends it to Spectacast Account, which passes it on by email
# (account: src/contact.ts). The subjects and their addresses are the same there.
CONTACT_TO = {'demo': CONTACT, 'support': SUPPORT, 'billing': 'billing@spectacast.com', 'privacy': 'privacy@spectacast.com'}
CONTACT_FORM = {
    'en': {'title': 'Write to us', 'topic': 'What is it about?',
           'topics': ('A demo or a quote', 'Help with Spectacast', 'An order or an invoice', 'Privacy and data'),
           'name': 'Your name', 'email': 'Email', 'company': 'Organisation', 'optional': 'optional', 'halls': 'Number of halls',
           'date': 'Date of the event', 'message': 'Message',
           'hint': 'For a demo, say what each hall has to do: remote speakers, phone mics, translation, badges at the doors.',
           'note': 'We use what you write only to answer you. The message reaches us by email and is not kept on the website.',
           'send': 'Send message', 'sending': 'Sending…', 'ok': 'Thank you. Your message is on its way.',
           'ok_text': 'We answer by email, to the address you gave.',
           'many': 'Too many messages came from here today. Please write to',
           'fallback': 'This page could not send your message. Send it from your own email program instead:',
           'open': 'Open my email program', 'trap': 'Leave this field empty', 'subject': 'Spectacast'},
    'de': {'title': 'Schreiben Sie uns', 'topic': 'Worum geht es?',
           'topics': ('Eine Demo oder ein Angebot', 'Hilfe mit Spectacast', 'Eine Bestellung oder Rechnung', 'Datenschutz und Daten'),
           'name': 'Ihr Name', 'email': 'E-Mail', 'company': 'Organisation', 'optional': 'optional', 'halls': 'Anzahl der Säle',
           'date': 'Datum der Veranstaltung', 'message': 'Nachricht',
           'hint': 'Für eine Demo: was jeder Saal leisten soll, also zugeschaltete Vortragende, Telefone als Mikrofone, Übersetzung, Badges an den Eingängen.',
           'note': 'Wir verwenden Ihre Angaben nur, um Ihnen zu antworten. Die Nachricht erreicht uns per E-Mail und wird nicht auf der Website gespeichert.',
           'send': 'Nachricht senden', 'sending': 'Wird gesendet …', 'ok': 'Danke. Ihre Nachricht ist unterwegs.',
           'ok_text': 'Wir antworten per E-Mail an die Adresse, die Sie angegeben haben.',
           'many': 'Heute kamen von hier zu viele Nachrichten. Bitte schreiben Sie an',
           'fallback': 'Diese Seite konnte Ihre Nachricht nicht senden. Senden Sie sie stattdessen aus Ihrem eigenen E-Mail-Programm:',
           'open': 'Mein E-Mail-Programm öffnen', 'trap': 'Dieses Feld bitte leer lassen', 'subject': 'Spectacast'},
    'es': {'title': 'Escríbenos', 'topic': '¿De qué se trata?',
           'topics': ('Una demo o un presupuesto', 'Ayuda con Spectacast', 'Un pedido o una factura', 'Privacidad y datos'),
           'name': 'Tu nombre', 'email': 'Correo electrónico', 'company': 'Organización', 'optional': 'opcional', 'halls': 'Número de salas',
           'date': 'Fecha del evento', 'message': 'Mensaje',
           'hint': 'Para una demo, di qué debe hacer cada sala: ponentes remotos, teléfonos como micrófonos, traducción, acreditaciones en los accesos.',
           'note': 'Usamos lo que escribes solo para responderte. El mensaje nos llega por correo electrónico y no se guarda en el sitio web.',
           'send': 'Enviar mensaje', 'sending': 'Enviando…', 'ok': 'Gracias. Tu mensaje está en camino.',
           'ok_text': 'Te respondemos por correo electrónico, a la dirección que has indicado.',
           'many': 'Hoy han llegado demasiados mensajes desde aquí. Escribe a',
           'fallback': 'Esta página no ha podido enviar tu mensaje. Envíalo desde tu propio programa de correo:',
           'open': 'Abrir mi programa de correo', 'trap': 'Deja este campo vacío', 'subject': 'Spectacast'},
    'it': {'title': 'Scrivici', 'topic': 'Di cosa si tratta?',
           'topics': ('Una demo o un preventivo', 'Aiuto con Spectacast', 'Un ordine o una fattura', 'Privacy e dati'),
           'name': 'Il tuo nome', 'email': 'Email', 'company': 'Organizzazione', 'optional': 'facoltativo', 'halls': 'Numero di sale',
           'date': "Data dell'evento", 'message': 'Messaggio',
           'hint': 'Per una demo, di\' cosa deve fare ogni sala: relatori remoti, telefoni come microfoni, traduzione, badge agli ingressi.',
           'note': 'Usiamo quello che scrivi solo per risponderti. Il messaggio ci arriva via email e non viene conservato sul sito.',
           'send': 'Invia il messaggio', 'sending': 'Invio in corso…', 'ok': 'Grazie. Il tuo messaggio è in arrivo.',
           'ok_text': "Ti rispondiamo via email, all'indirizzo che hai indicato.",
           'many': 'Oggi da qui sono arrivati troppi messaggi. Scrivi a',
           'fallback': 'Questa pagina non è riuscita a inviare il messaggio. Invialo dal tuo programma di posta:',
           'open': 'Apri il mio programma di posta', 'trap': 'Lascia vuoto questo campo', 'subject': 'Spectacast'},
}


def contact_form(lang):
    """The form on the Contact page. It needs site.js to send, so it shows only once the script is there
    (html.js); without it the page is the four addresses, as before."""
    f, e = CONTACT_FORM[lang], lambda t: html.escape(t, quote=True)
    opt = f' <small>{e(f["optional"])}</small>'
    topics = ''.join(f'<option value="{k}" data-to="{CONTACT_TO[k]}">{e(t)}</option>' for k, t in zip(CONTACT_TO, f['topics']))
    return f'''<form class="c-form" id="write" data-contact lang="{lang}" hidden
  data-sending="{e(f['sending'])}" data-many="{e(f['many'])}" data-fallback="{e(f['fallback'])}" data-open="{e(f['open'])}" data-subject="{e(f['subject'])}">
  <h2>{e(f['title'])}</h2>
  <div class="c-fields">
    <label class="sc-field wide"><span>{e(f['topic'])}</span><select class="sc-select" name="topic">{topics}</select></label>
    <label class="sc-field"><span>{e(f['name'])}</span><input class="sc-input" name="name" required maxlength="200" autocomplete="name"></label>
    <label class="sc-field"><span>{e(f['email'])}</span><input class="sc-input" type="email" name="email" required maxlength="254" autocomplete="email"></label>
    <label class="sc-field wide"><span>{e(f['company'])}{opt}</span><input class="sc-input" name="company" maxlength="200" autocomplete="organization"></label>
    <label class="sc-field for-demo"><span>{e(f['halls'])}{opt}</span><input class="sc-input" name="halls" maxlength="60" inputmode="numeric"></label>
    <label class="sc-field for-demo"><span>{e(f['date'])}{opt}</span><input class="sc-input" name="date" maxlength="60"></label>
    <label class="sc-field wide"><span>{e(f['message'])}</span><textarea class="sc-textarea" name="message" required maxlength="4000" rows="6" aria-describedby="c-hint"></textarea>
      <span class="sc-hint for-demo" id="c-hint">{e(f['hint'])}</span></label>
    <label class="c-trap" aria-hidden="true"><span>{e(f['trap'])}</span><input name="website" tabindex="-1" autocomplete="off"></label>
  </div>
  <p class="c-note">{e(f['note'])} <a href="{url(lang, 'privacy')}">{LABELS[lang]['privacy']}</a></p>
  <p class="c-send"><button class="sc-btn sc-btn--primary" type="submit">{e(f['send'])}</button><span class="c-status" role="status" aria-live="polite"></span></p>
  <div class="c-done" hidden tabindex="-1"><h2>{e(f['ok'])}</h2><p>{e(f['ok_text'])}</p></div>
</form>'''


# The words of each audience's link on the home page, also its page title.
AUDIENCE_LINK = {'for-organisers': 'For congress organisers →', 'for-production': 'For AV and production teams →',
                 'for-venues': 'For venues →', 'for-organisations': 'For companies and institutions →'}


def home_text(lang, t):
    return t if lang == 'en' else T.BODY[t][lang]


def md_page(lang, key):
    v = dict(C.VALUES[lang])
    v['date'] = DATE_OF.get(key, DATE)[lang]
    for k, name in (('terms', 'TERMS_URL'), ('refunds', 'REFUND_URL'), ('privacy', 'PRIVACY_URL'),
                    ('security', 'SECURITY_URL'), ('contact', 'CONTACT_URL')):
        v[name] = url(lang, k)
    v['VAT_WHERE'] = C.VAT_WHERE[lang]
    # A worked example for the audience pages: three halls with everything, for one event.
    v['EVENT_COMPLETE'] = euro(lang, C.PRICES['Complete'][1], 0)
    v['EVENT_COMPLETE_X3'] = euro(lang, 3 * C.PRICES['Complete'][1], 0)
    v['MINUTE_GROSS'] = euro(lang, gross(lang, C.MINUTE, 3), 3)
    assert v['MINUTE_PRICE'] == euro(lang, C.MINUTE, 2), v['MINUTE_PRICE']
    md = (HERE / 'pages' / f'{key}.{lang}.md').read_text()
    if key in PRODUCTS or key in DOCS or key in INFO or key in STORY_PAGES:
        md = product_blocks(lang, md)
    md = md.replace('{{downloads}}', downloads_block(lang))
    md = re.sub(r'\{\{(\w+)\}\}', lambda m: v[m.group(1)], md)
    body = mark(markdown.markdown(md, extensions=['tables', 'fenced_code']))
    if key == 'pricing':
        body = body.replace('<!--PLANS-->', plans_html(lang))
    title = text_of(re.search(r'<h1>(.*?)</h1>', body).group(1))
    # The description is the first paragraph after the title (for the legal pages: the paragraph after the date).
    paras = [text_of(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', body, re.S)]
    paras = [p for p in paras if len(p) > 60]
    description = paras[0] if paras else title
    if len(description) > 200:
        description = description[:197].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    if 'class="todo"' in body:
        body = f'<p class="draft-note">{LABELS[lang]["draft"]}</p>\n' + body
    main = 'pricing' if key == 'pricing' else 'product' if key in PRODUCTS else 'doc'
    if key in STORY_PAGES:
        main = f'product story {key}'
    if key in AUDIENCES:
        title = home_text(lang, AUDIENCE_LINK[key]).rstrip(' →')
    if key in PRODUCTS or key in STORY_PAGES:
        body = product_layout(lang, key, body)
    if key in INFO:
        main = f'product info {key}'
        body = info_layout(lang, key, body)
    if key in DOCS:
        main = 'doc guide'
        body = f'{doc_nav(lang, key)}\n<article>\n{body}\n</article>'
    return frame(lang, key, title, description, body, main)


# ---------- home page ----------

def norm(t):
    return re.sub(r'\s+', ' ', t).strip()


def home_page(lang):
    """The home page: home.html is the English body, the other languages are made from it with home_texts.py."""
    body = (HERE / 'home.html').read_text()
    desc_en = next(iter(T.HEAD))
    if lang != 'en':
        def sub(m):
            raw = m.group(1)
            t = norm(html.unescape(raw))
            if not t or t in T.KEEP:
                return m.group(0)
            if t not in T.BODY:
                raise SystemExit(f'home page: no {lang} translation for {t!r} (add it to src/home_texts.py)')
            lead, trail = raw[:len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()):]
            return '>' + lead + html.escape(T.BODY[t][lang], quote=False) + trail + '<'

        body = re.sub(r'>([^<]+)<', sub, body)

        def alt(m):
            t = norm(html.unescape(m.group(1)))
            if t not in T.BODY:
                raise SystemExit(f'home page: no {lang} translation for the image text {t!r}')
            return f'alt="{html.escape(T.BODY[t][lang])}"'
        body = re.sub(r'alt="([^"]+)"', alt, body)
        # A screenshot in this language when there is one.
        body = re.sub(r'(/img/screens/[\w-]+)-en\.webp',
                      lambda m: f'{m.group(1)}-{lang}.webp' if (OUT / f'{m.group(1)[1:]}-{lang}.webp').is_file() else m.group(0),
                      body)
    for key in PAGES:  # links written for English point to the same page in this language
        body = body.replace(f'href="{url("en", key)}"', f'href="{url(lang, key)}"') if key != 'home' else body
    body = body.replace('{{cta}}', f'<div class="cta-row">{cta_buttons(lang, how=True)}</div>')
    body = body.replace(' →<', '\u00a0→<')  # an arrow never starts a line of its own
    # Pictures and the plans, put in after the page's own text is translated: they bring their own.
    body = re.sub(r'<!--story:(\w+)-->', lambda m: visuals.story(lang, m.group(1)).strip(), body)
    body = body.replace('<!--venue-->', visuals.venue(lang))
    body = body.replace('<!--plans-->', plans_row(lang))
    description = desc_en if lang == 'en' else T.HEAD[desc_en][lang]
    return frame(lang, 'home', T.TITLE[lang], description, body.rstrip('\n'), 'home')


# ---------- checks ----------

def check(written):
    """Every page in every language, and every link between our pages pointing at something that exists."""
    problems = []
    for key, paths in PAGES.items():
        missing = [l for l in LANGS if l not in paths]
        if missing:
            problems.append(f'{key}: no page in {", ".join(missing)}')
    ids = {}
    for path, text in written.items():
        ids[path] = set(re.findall(r'\bid="([^"]+)"', text))
    for path, text in written.items():
        for ref in re.findall(r'(?:href|src)="([^"]+)"', text):
            if ref.startswith(('mailto:', 'http://', 'https://')):
                continue
            if ref.startswith('#'):
                target, frag = path, ref[1:]
            else:
                if not ref.startswith('/'):
                    problems.append(f'{path}: relative link {ref}')
                    continue
                if '..' in ref.split('/'):
                    problems.append(f'{path}: link with .. {ref}')
                    continue
                if any(ref == a or ref.startswith(a + '/') or ref.startswith(a + '?') for a in OTHER_APPS):
                    continue
                target, _, frag = ref.partition('#')
                target = target.split('?', 1)[0]
                f = OUT / target.lstrip('/')
                if target.endswith('/'):
                    f = f / 'index.html'
                if not f.is_file():
                    problems.append(f'{path}: broken link {ref}')
                    continue
                target = target if target.endswith('/') else None
            if frag and target is not None:
                if target not in ids:
                    problems.append(f'{path}: anchor {ref} points to a page this build does not make')
                elif frag not in ids[target]:
                    problems.append(f'{path}: no anchor #{frag} on {target}')
    for path, text in written.items():
        for token in re.findall(r'\{\{(?:story|loop|closeup|shot|phone|plans|fit|cta|venue)\b[^<]{0,60}', text):
            problems.append(f'{path}: a picture or button written in the page was not understood: {token}')
    if 'class="todo"' in ''.join(written.values()) and LAUNCHED:
        problems.append('placeholders [..] are still on the pages at launch')
    return problems


def sitemap(keys):
    rows = []
    for key in keys:
        alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{url(l, key)}"/>' for l in LANGS)
        for lang in LANGS:
            rows.append(f'  <url>\n    <loc>{SITE}{url(lang, key)}</loc>{alts}\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + '\n'.join(rows) + '\n</urlset>\n')


def main():
    written = {}
    for key, paths in PAGES.items():
        for lang, path in paths.items():
            page = home_page(lang) if key == 'home' else md_page(lang, key)
            d = OUT / path
            d.mkdir(parents=True, exist_ok=True)
            (d / 'index.html').write_text(page)
            written['/' + path] = page
    (OUT / 'sitemap.xml').write_text(sitemap(PAGES))
    (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    print(f'wrote {len(written)} pages, sitemap.xml and robots.txt')
    if '--check' in sys.argv:
        problems = check(written)
        for p in problems:
            print('PROBLEM', p)
        if problems:
            sys.exit(1)
        print('check: every page in', ', '.join(LANGS), 'and every link resolves')


if __name__ == '__main__':
    main()
