# 2027-01-02 — Pages rollout for the 41 new repos

## What I looked at

The 41 repos pushed on 2027-01-01: README, visual card, licence, CI, PLAN.md and a release each.
None of them has a landing page yet, so Pages would have nothing to serve.

The gate is `tools/verify.py` (the repo-presentation skill's own check, copied into this repo).
Its surfaces: landing at `docs/index.html`, app at `docs/play/index.html`, six badge SVGs,
`docs/assets/app-desktop.png`, README Support section, the support block, the portrait, offline
honesty, no Apple targets.

## What I did

- Wrote `reports/2027-01-pages-rollout/PLAN.md` — tiers, batches, phases, the Pages setting.
- Told the owner the one setting to pick: **main → /docs**, same for all 41.
- Batch 1 landed: landing pages for audix, croniq, deckr, shet, regexr, each its own design,
  with the house support block, the portrait, the UPI QR, a favicon and six local badges.
  Each one reads 52 checks · 0 failed in `tools/verify.py`; the 8 warnings are the app-shaped
  checks a Windows desktop app cannot meet (no docs/play/, no screenshot).

## Evidence

    reports/2027-01-pages-rollout/PLAN.md   the plan
    docs/index.html in each batch-1 repo    the landing page

## Added on the owner's follow-up

- `reports/2027-01-pages-rollout/PLAN.md` gained a **Linux track**: 31 of 41 repos can run on
  Linux (29 eframe apps, tp-radio's C99 edition, the-elder-crypts in any browser) and 10 are
  Windows only. The track: ubuntu CI job, a screenshot from the Linux build into
  `docs/assets/app-desktop.png`, a Linux release artifact, and a Linux line on the page.
- `reports/2027-01-pages-rollout/pages-links.md`: the 41 Pages settings links and live URLs.

## Still open

- Screenshots: no display on the build machine, so `docs/assets/app-desktop.png` is missing in
  every repo. It is listed in each repo's PLAN.md.
- Batches 2–8, the-elder-crypts demo, the documentation pass and the unwrap fixes.
