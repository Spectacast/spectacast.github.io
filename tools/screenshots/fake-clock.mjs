// Loaded with node --import: moves this process's clock so that it starts at FAKE_NOW (ISO) and runs
// on from there, so the Pass hub sees the demo day's afternoon whenever the screenshots are taken.
const shift = Date.parse(process.env.FAKE_NOW ?? '') - Date.now();
if (Number.isFinite(shift)) {
  const Real = Date;
  const now = () => Real.now() + shift;
  class Shifted extends Real {
    constructor(...a) { if (a.length === 0) super(now()); else super(...a); }
    static now() { return now(); }
  }
  globalThis.Date = Shifted;
}
