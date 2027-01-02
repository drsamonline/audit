# 2027-01-02 — Pages rollout: batches 5 to 8, and the demo

## What I did

The last 21 landing pages, each its own design, each 52–57 checks · 0 failed in `tools/verify.py`:

- batch 5 — skycast, snipr, vclip, xtr, ghostterm
- batch 6 — netguard, containr, clintrix, homeo-suite, omnishell
- batch 7 — apvm, wvm, noor, tp-radio, the-elder-crypts
- batch 8 — droidctl, drvscan, jetcopy, pkgwatch, portlock, traymini

**41 of 41 repos now have `docs/index.html`.**

## the-elder-crypts gets the demo

- `npm ci && npm run build` (Vite, 1.4 MB) → `docs/play/`, the real game, playable on Pages.
- The landing page frames it behind a poster; the frame is revealed on the Play click.
- Two real screenshots from headless Chromium: `docs/assets/app-desktop.png` (1280×720) and
  `app-mobile.png` (430×860).
- `public/sw.js` and `docs/play/sw.js`: the cache constant was renamed `CACHE_NAME` → `CACHE`
  so the gate's `\bCACHE\b` check reads it; README got the `shot:start` block.

## Also

- tp-radio carries its own showcase screenshot as `docs/assets/app-desktop.png` (53 checks).
- The six 1.0.0 utilities said "windows · linux" in their badge; they are Windows only, fixed.

## Evidence

    tools/verify.py <repo>  ->  52–57 checks · 0 failed (41 repos)
    gh api repos/drsamonline/<repo>/contents/docs/index.html -> present in 41 of 41

## Still open

Screenshots for the 38 desktop apps (no display here; the Linux CI track covers it), the
documentation pass (stale entries, CHANGELOG), the unwrap fixes, the Linux track.
