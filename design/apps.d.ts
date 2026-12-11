// Types for apps.js (TypeScript modules such as Pass import it).

export interface AppSwitcherOptions {
  /** en, it, de or es; anything else is English. */
  lang?: string;
  /** The app this page belongs to: 'account', 'pass', 'program' or 'door'. */
  current?: 'account' | 'pass' | 'program' | 'door';
  /** Where Account is on this site ('/account'), or null when there is none. */
  account?: string | null;
  /** Where Pass is on this site ('/pass', '' at the root), or null when there is none. */
  pass?: string | null;
  /** The desktop apps line (spectacast.com downloads); false where there is no internet. */
  downloads?: boolean;
}

/** The switcher: a button and its menu, to put in a header. */
export function appSwitcher(options?: AppSwitcherOptions): HTMLElement;

export interface ContactLinkOptions {
  /** en, it, de or es; anything else is English. */
  lang?: string;
  /** The subject the website's form opens on. Default: support. */
  about?: 'support' | 'demo' | 'billing' | 'privacy';
}

/** The link to the website's contact form, for the header tools. */
export function contactLink(options?: ContactLinkOptions): HTMLAnchorElement;

/** The contact page's address in that language. */
export function contactUrl(lang?: string): string;

export interface ThemeSwitchOptions {
  lang?: string;
  /** localStorage key of the choice. Default: sc.theme. */
  key?: string;
  onChange?: (theme: 'auto' | 'light' | 'dark') => void;
}

/** The Auto / Light / Dark segment; it sets <html data-theme> and remembers the choice. */
export function themeSwitch(options?: ThemeSwitchOptions): HTMLElement;
