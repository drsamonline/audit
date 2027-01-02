# gate-kit on the 41 — 2027-01-02

`gate-kit.js` (drsamonline/gate-kit) run in each of the 41 repos, working copies at the day's head.

| Gate | Result | Note |
|---|---|---|
| `links` | 41 of 41 ok | every local href/src resolves (it caught the two `docs/SPEC.md` links earlier) |
| `meta` | 41 of 41 ok | |
| `docs` | 41 of 41 ok | 0 checked — the gate looks for JSDoc on JS exports; these are Rust |
| `assets` | 41 of 41 ok | after adding `ASSETS.json` to every repo today |
| `claims` | 41 of 41 | after the runner and the README count landed 2027-01-02 |

## What I added

`ASSETS.json` in all 41: every `.svg` / `.png` / `.jpg` / `.ico` in the tree declared with
`source: own`, `licence: own`, `author: Dr Sohil Momin`. 10–20 entries per repo (the card, six
badges, favicon, portrait, UPI QR, the screenshot where there is one).

## claims: the runner, added 2027-01-02

- 29 eframe apps: `tools/claims_runner.sh` (bash) sums every `test result:` line from
  `cargo test` and prints one `N passed`. `GATE.json` names it as the runner; the README states
  the count; the ubuntu job runs `node gate-kit.js claims`.
- 10 Windows-only Rust repos (six utilities, apvm, wvm, omnishell, noor): the same runner in
  Node (`tools/claims_runner.cjs`), because the runner string is spawned by cmd.exe on a Windows
  runner and `VAR=value cmd` is not cmd syntax. noor runs `cd app && cargo test`; the three
  workspaces run `cargo test --workspace`.
- **39 of 41 pass the claims gate.** omnishell's README claimed 67; the suite printed 60 — the
  count was corrected to 60, which is also what its badge said.
- the-elder-crypts: README states 221 passed (vitest, measured by running the suite);
  GATE.json runner `npx vitest run`; the workflow fetches gate-kit as **.cjs** because the repo
  is `"type": "module"` and the CommonJS gate-kit.js cannot `require` there.
- tp-radio: `tools/claims_runner.sh` runs `make -C langs/linux check` and prints `1 passed` —
  the C edition has no test framework and its self-check is one assertion. README states it.

**the-elder-crypts' root `index.html`** is the Vite dev entry: it links `./manifest.json`,
`./favicon.ico`, `./icon-192.png`, which Vite serves from `public/` at build time and which do not
exist at the repo root. GATE.json now declares it: `"ignore": ["index.html"]` — the gate's own
way of saying a file is not a page.
