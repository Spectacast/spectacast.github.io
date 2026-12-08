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
