# Pages rollout — 41 repos, 2027-01

The 41 repos pushed on 2027-01-01 (apvm … omnishell) have a README, a visual card, a licence,
a CI workflow, a PLAN.md and a release. None of them has a landing page. This is the plan to
give each one its own, phase by phase and batch by batch.

## What the owner has to set in GitHub Pages

For every repo: **Settings → Pages → Source: Deploy from a branch → Branch: `main` → Folder: `/docs`**.
One choice, same for all 41. Nothing else to select.

The landing page is `docs/index.html`. Where a repo has something that runs in a browser, the
demo sits beside it at `docs/play/index.html` and the landing page frames it.

## Tiers

The gate in `tools/verify.py` decides what each repo is asked for.

| Tier | Repos | Landing | Demo at docs/play/ | Screenshot |
|---|---|---|---|---|
| app | the-elder-crypts | yes | yes — the game itself | yes |
| app-no-demo | the other 40 | yes | no | yes |

The other 40 are Windows desktop apps (Rust + Win32 / eframe). They cannot run in a browser, so
there is no demo page for them; the landing page carries the card and the download route instead.
A demo page is only honest where the thing actually runs, which is the-elder-crypts.

## What each repo needs

1. `docs/index.html` — its own design, no two alike: palette, type and layout motif chosen for
   what the app does.
2. `docs/assets/support-portrait.jpg` and `docs/assets/upi-qr.svg` — copied from the kit.
3. The support block from the house block (six handles, `upi://pay` with no `am=`, portrait).
4. Six local badge SVGs carrying real claims (`badge-live`, `badge-tests`, `badge-build`,
   `badge-licence`, `badge-offline`, `badge-deps`).
5. `docs/assets/app-desktop.png` — a real screenshot. **Blocked**: these are Windows GUI apps and
   the build machine has no display. Every repo's PLAN.md already lists this as open.
6. README link to the live page.


## Linux track

31 of the 41 can run on Linux; 10 cannot.

| Group | Repos |
|---|---|
| Cross-platform eframe/egui apps, SPEC targets "Windows 10/11 & Linux" (29) | audix, clintrix, containr, croniq, datacmp, dayflow, deckr, docx2md, envx, ghostterm, homeo-suite, imgkit, invoix, iotrap, mediaforge, meetnote, netguard, nexdir, pdfx, pubz, regexr, renamx, restx, shet, signdoc, skycast, snipr, vclip, xtr |
| Linux edition already in the tree (`langs/linux`, C99) | tp-radio |
| Runs in any browser | the-elder-crypts |
| Windows only (Win32, WASAPI, registry, ADB, driver store) | apvm, wvm, noor, omnishell, droidctl, drvscan, jetcopy, pkgwatch, portlock, traymini |

What the Linux track adds, per repo:

1. An `ubuntu-latest` job beside the Windows one: install the egui system libraries
   (`libxkbcommon-dev`, `libxcb-render0-dev`, `libxcb-shape0-dev`, `libxcb-xfixes0-dev`,
   `libgtk-3-dev`), then `cargo check`, `cargo test`, `cargo build --release`.
2. A screenshot from the Linux build: run the release binary under `xvfb-run` and capture it into
   `docs/assets/app-desktop.png` — the same file the landing page gate asks for, which is the one
   surface no repo has yet.
3. A Linux artifact on the release: `tar.gz` with the binary and the licence.
4. A Linux line on the landing page and in the README, next to the Windows download.

Nothing here is claimed until the ubuntu job is green in CI.

## Batches

| Batch | Repos | Why now |
|---|---|---|
| 1 | audix, croniq, deckr, shet, regexr | done 2027-01-02 |
| 2 | datacmp, dayflow, docx2md, envx, imgkit | done 2027-01-02 |
| 3 | invoix, iotrap, mediaforge, meetnote, nexdir | done 2027-01-02 |
| 4 | pdfx, pubz, renamx, restx, signdoc | done 2027-01-02 |
| 5 | skycast, snipr, vclip, xtr, ghostterm | done 2027-01-02 |
| 6 | netguard, containr, clintrix, homeo-suite, omnishell | done 2027-01-02 |
| 7 | apvm, wvm, noor, tp-radio, the-elder-crypts | done 2027-01-02 · the-elder-crypts demo live at docs/play/ |
| 8 | droidctl, drvscan, jetcopy, pkgwatch, portlock, traymini | done 2027-01-02 |

## Phases

| Phase | Work | State |
|---|---|---|
| 1 | Landing page kit: support block, portrait, QR, badge generator, builder | in progress |
| 2 | Batches 1–8: one landing page per repo, pushed, verified with `tools/verify.py` | done: 41 of 41 |
| 3 | Demo page for the-elder-crypts: build `dist/`, publish it at `docs/play/` | done 2027-01-02 |
| 4 | Documentation pass: README live link, stale entries out, CHANGELOG.md per repo | not started |
| 5 | Fixes from each PLAN.md: unwrap calls (386 across 24 repos), tests for the 2 repos with none | production unwraps 96 → 63; noor tests added; tp-radio self-check in CI |
| 5b | Linux track: ubuntu CI job, Linux screenshot into docs/assets/app-desktop.png, Linux release artifact, README line (31 repos) | done for the 29 (2027-01-02) |
| 6 | Session save; next session: cross-repo synthesis over the whole fleet | saved 2027-01-02 |

## Order of work

Quick wins first: batch 1 landed on 2027-01-02 — audix, croniq, deckr, shet, regexr, each 52 checks 0 failed in `tools/verify.py`. Each batch is
pushed and verified before the next one starts, and this file is updated as batches land.
