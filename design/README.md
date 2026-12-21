# Spectacast design system: Paper

One style file, one token file and the fonts, shared by every Spectacast module
(Pass, Program, Translator, Mic, Meet, Director). Open `guide.html` for the one-page brand guide
with every component in light, dark and console.

| file | what |
|---|---|
| `spectacast.css` | tokens (`--sc-*`), base (`class="sc"`), components (`sc-btn`, `sc-badge`, `sc-dot`, `sc-table` / `sc-table--wrap`, `sc-tile`, `sc-dialog`, `sc-toast`, `sc-stale`, forms, tabs, chips, meter) |
| `apps.js` | the app switcher: a header button that lists the Spectacast web apps (Account, Pass, Program, door app) and the desktop downloads; EN/DE/ES/IT |
| `icons.mjs` | the button icons: edit the list, run `node design/icons.mjs` to rewrite their block in spectacast.css |
| `tokens.json` | the same values for native code (Mic Android/iOS, Meet and Mic desktop) |
| `fonts/` | Inter, Inter Tight, JetBrains Mono (latin + latin-ext, variable, SIL OFL) |
| `guide.html` | brand guide and component sheet |
| `check-pages.mjs` | the page check every module runs in CI: each page in EN, DE, ES, IT, light and dark; fails on a blank page, a script or console error, `undefined` or an unfilled `{placeholder}`, or a sentence left in English; saves screenshots |
| `sync.sh` | copies the files into a module (`sync.sh <design-folder> <tools-folder>` also copies the page check) |

## Use it

```sh
./design/sync.sh ../pass/web/static/design   # any folder the module serves
```

```html
<html class="sc">
<link rel="stylesheet" href="/static/design/spectacast.css">
```

Modules **copy** the files (never link to spectacast.com): hall PCs run without internet and a
change here must not reach a live show until the module ships it. Change the design here,
bump `VERSION`, then sync each module in its own PR.

Theme follows the system; `<html data-theme="light|dark">` forces one. Director panels add
`data-surface="console"` (always dark, one step deeper).

## Rules (from the brand spec)

- Red (`--sc-live`) only for on air, recording, "you are live". Problems are ink with an icon.
- Every status has a word or an icon; colour is extra.
- Selected = ink fill. Director Preview = 2px ink outline; Program live = red fill.
- No layout shift: mode-dependent controls keep their space (`visibility: hidden`).
- Compact cards, fixed column widths, row actions on hover.
- Director panel layout changes only with Liviu's OK; colours, type and components may change.

Light `ok`, `warn` and `live` are one shade darker than the first mock-ups so small text passes
WCAG AA on paper and white (`#2a6f46`, `#8a5208`, `#cf2e25`). Red fills with white text use
`--sc-live-fill` (`#cf2e25`) in every theme.

## Page check

```sh
./design/sync.sh ../translator/web/design ../translator/scripts
cd ../translator && node scripts/check-pages.mjs scripts/page-check.json
```

The config names the pages, how to start the module's server, and the words that rightly stay the
same in every language (see the comment at the top of `check-pages.mjs`). It needs Playwright with
Chromium (`npm i --no-save playwright && npx playwright install --with-deps chromium`).

## Changes

- 0.1.7: button icons (`data-icon="save"` on `sc-btn`, `sc-tab`, `sc-chip`, `sc-header-link`; 40 line icons, list and generator in `icons.mjs`, drawn in the text colour with a 6px gap); `sc-savebar` (one sticky row: Save, Revert and one note slot that never adds a row).

- 0.1.6: `check-pages.mjs`, the page check; `sc-dialog` styles its header, body and footer also inside a `<form method="dialog">` (Pass and Program dialogs had no padding).

- 0.1.5: one app chrome everywhere: language and theme are menu buttons (`sc-menu`, `sc-menu--lang`, `sc-menu--theme`; `languageMenu()`, `themeSwitch()`, `wireMenus()` in apps.js) that keep their size however many languages there are; `--sc-page-x` (24px, 16px on phones) for header and page margins; `sc-header-tools` (right of the header, also on phones), `sc-header-link` (`sc-header-link--icon`: icon only on phones), `sc-header-who`, `sc-subnav` (sections row under the header), `sc-page` / `sc-page--narrow`, `sc-seg--sm` (Director); `apps.js` adds `contactLink()` (website contact form in the page's language) and `themeSwitch()` (the Auto / Light / Dark segment).
- 0.1.4: app switcher (`apps.js` + `sc-apps*` styles): one button left of the lockup on signed-in pages.
- 0.1.3: `data-surface="console"` wins over the theme rules even on `<html>`.
- 0.1.2: `[hidden]` always hides; `sc-table--wrap` (text wraps, rows grow); `sc-dot--off`; `sc-stale` for a page that lost its server; `sc-toast`; table scroll box keeps screen-reader text inside.
- 0.1.1: hover-only actions (`sc-row-actions`, `sc-overlay-actions`) are transparent, not hidden, so the keyboard reaches them.
- 0.1.0: first version.

Still built per page (candidates for later): row menu / popover, file picker, stepper, expandable row.
