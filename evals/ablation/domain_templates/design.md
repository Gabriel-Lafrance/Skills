# Design

Irreducible UI, UX, and editorial judgment calls (mechanically enforceable copy, color, and lint rules run via `bun run check`).

## Editorial layout and tone

- Calm first-party Apple feel: warm paper (light), warm graphite (dark), one mint signal. Never add a third signal color.
- Keep forecast results and Brief surfaces as open editorial sections with hairlines and whitespace, never stacks of rounded, filled cards or nested panels.
- Show only what everyone needs at first glance; put supporting depth one level down in collapsed `<Disclosure>` or `<ForecastDisclosure>` sections.
- Keep published probability, evidence, version, timestamp, and compared venue-price snapshots visually distinct from live/current settlement terms.
- A market grouped across venues shows each venue's own price, gap, and settlement conditions clearly, including cross-venue settlement comparison when multiple venues exist.
- Never color a gap or movement green or red (direction is not good or bad).
- Plain, independent research voice: say Tracker, Insight, Alert, Brief, Gap, Dashboard (plans: Free, Forecaster, Superforecaster). Never imply trading, betting, advice, or guaranteed outcomes.

## Privacy and honesty

- Trackers and Insights are private: never show other users' counts or activity.
- Never blur or fake content behind paywalls, or caption empty lists ("No X yet"); omit or show the real action.
- Never expose internal prompts, raw agent logs, or admin Method details to customers.
- Respect reduced motion, visible focus, 4.5:1 contrast, and 44px touch targets on mobile.
- Public copy supports English and natural Quebec French (`/fr`).
