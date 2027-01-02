# gate-kit on the 41 — 2027-01-02

`gate-kit.js` (drsamonline/gate-kit) run in each of the 41 repos, working copies at the day's head.

| Gate | Result | Note |
|---|---|---|
| `links` | 41 of 41 ok | every local href/src resolves (it caught the two `docs/SPEC.md` links earlier) |
| `meta` | 41 of 41 ok | |
| `docs` | 41 of 41 ok | 0 checked — the gate looks for JSDoc on JS exports; these are Rust |
| `assets` | 41 of 41 ok | after adding `ASSETS.json` to every repo today |
| `claims` | 0 of 41 | README states no "N passed" count, so there is nothing to check against |

## What I added

`ASSETS.json` in all 41: every `.svg` / `.png` / `.jpg` / `.ico` in the tree declared with
`source: own`, `licence: own`, `author: Dr Sohil Momin`. 10–20 entries per repo (the card, six
badges, favicon, portrait, UPI QR, the screenshot where there is one).

## What is still open

**claims.** The gate wants the README to state the number its suite printed, and a runner to
print it. The repos carry `tests: N passing` in a shields badge, which the gate cannot read, and
the Rust runner is `cargo test`, whose output format the gate does not parse. Adopting it means a
small Rust runner shim — a real piece of work, not a copy.

**the-elder-crypts' root `index.html`** is the Vite dev entry: it links `./manifest.json`,
`./favicon.ico`, `./icon-192.png`, which Vite serves from `public/` at build time and which do not
exist at the repo root. It is the only page the links gate had to be told about.
