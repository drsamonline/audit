# 2027-01-02 — Session save: the 41 new repos, end of day

## What the day produced

| Step | Result |
|---|---|
| Push 41 zips to new repos | 41 of 41 on main, one commit each, 29 MIT LICENSE files added |
| README, visual card, badges, support block | 41 of 41 (29 READMEs written, 12 upgraded) |
| CI | 41 of 41 green (cargo check + test on windows-latest; node for the-elder-crypts; make for tp-radio) |
| PLAN.md audit | 41 |
| Releases | 41 (v0.1.0 / v1.0.0 / omnishell v0.2.0) |
| Landing pages | 41 of 41, each its own design, 52–57 checks · 0 failed |
| Demo page | the-elder-crypts, built with Vite, at docs/play/, playable on Pages |
| Screenshots | the-elder-crypts (desktop + mobile, headless Chromium), tp-radio showcase, 29 Linux builds from Xvfb |
| Linux track | 29 ubuntu CI jobs green; `<repo>-linux-x64.tar.gz` on 29 releases; README Linux line |
| Docs pass | CHANGELOG.md in 41; stale PLAN lines fixed; platform badges corrected (apvm, wvm + the six 1.0.0 utilities) |
| Unwrap pass | production unwraps 96 → 63 (portlock 14, drvscan 17, restx 2); 290 are in tests |
| Tests | noor: 4 unit tests for the Insert code parser; tp-radio: `make check` self-check now in CI |
| Bugs found and fixed | tp-radio missing `<strings.h>`; the-elder-crypts CI branch; snipr python3 + shell test + 30 s timeout; xtr drive-letter path check |

## Pages

All 41 have Pages on, main /docs. 9 repos had the Website field set by the owner; the API refuses
that write (403), so the 32 links went to the owner by hand.

## Evidence

    log/2027-01/2027-01-02-pages-rollout.md
    log/2027-01/2027-01-02-pages-rollout-batches-2-4.md
    log/2027-01/2027-01-02-pages-rollout-batches-5-8.md
    log/2027-01/2027-01-02-linux-track.md
    log/2027-01/2027-01-02-docs-pass.md
    log/2027-01/2027-01-02-unwrap-pass.md
    reports/2027-01-pages-rollout/PLAN.md, pages-links.md

## Next session

Cross-repo synthesis over the whole fleet: which repos help each other, which share a crate or a
pattern, what to merge, what to retire. The 41 new repos are the largest block of unlinked code in
the account — 29 of them are the same eframe shape and share no kit.
