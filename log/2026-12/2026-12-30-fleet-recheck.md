# 2026-12-30 — Re-check: the fleet went from 100 to 237

## What I looked at

The account, again, two months after the 3 November audit. Every repository listed, every code
repository cloned (depth 1) and re-scanned, and the result diffed against `state/fleet-audit.json`
as it stood at the last audit.

    237 repositories now      100 at the 3 November audit
    138 added                 1 gone, 99 touched since
    225 cloned and scanned    11 not cloned: 7 dumps, GAMEASSETS, GAMEASSETS2, LARGE_GLOBE,
                              corpus-extendum-vault-01 — data, not code

## What was wrong

Nothing was wrong; the fleet simply grew. What the re-check does show is which of November's
recommendations were taken and which were not.

**Kits.** 18 shared kits became 39, and adopters went from 7 to 12. The two that carry the estate
doubled their reach — `web-kit` 25 → 62, `export-kit` 8 → 48 — because the 38 new `app-*` repos all
sit on them. Three kits that the audit said to adopt or delete were adopted: `repertory-kit`
(abhilekh, drsamonline.github.io), `srs-kit` (NIDHI, app-study) and `ml-kit` (NIDHI). The 19 new
kits tell a different story: only `test-kit` has a consumer (3), and 27 kits in total now have no
adopter — the "kit with no consumer" pattern repeated at a larger scale.

**The retire list.** `compress-kit` was archived — as recommended. `optical-kit` was archived too,
which the audit said to keep; `frame-kit`, its pair, still carries the three optical senders.
`smartnote-scheduler` and `motion-kit` were archived as well.

**The gone repo is a rename, not a deletion.** `kent-repertory-explorer` is now
`Repertorium-Publicum` — the same Repertorium Publicum Explorer, moved and renamed.

## What I changed

    state/fleet-audit.json      refreshed: 237 repos, kits and adopters, per-repo loc/units/release
    log/2026-12/2026-12-30-fleet-recheck.md   this entry

No repository outside `audit` was touched.

## Evidence

    measure             3 Nov 2026      30 Dec 2026
    repositories        100             237
    code repositories   100             226
    scanned             100             225
    lines of app code   4,356,863       14,279,486
    named code units    9,026           23,922
    files               47,176          87,555
    kits                18              39
    kits with an adopter 7              12
    kits with none      11              27

The 14.3M lines are flattered by `collection1` (7.7M lines, a cleaned collection of 56 open-source
projects) — without it the new code is 1.86M lines.

**Grew most, 3 Nov → 30 Dec (lines of app code):**

    skills                 +135,644
    HMS                     +40,846
    drsamonline.github.io   +34,269
    NEO                     +28,487
    The_Browser             +21,448
    smartbill-app           +19,682
    lexora                  +15,001
    ai-bridge               +11,795
    ziptastic                +8,351
    All4ONE                  +5,155

**Shrank (deliberate removals, not damage):** open-materia-medica −48,200, remedy-relationship-
explorer −3,690, bmi-bmr-tdee-macros-fluid-calculator −2,090, boericke-repertory −1,990,
chalk-lan −1,834, app-encrypted-case-log −1,161, mnemosyne-companion −1,085, skin-case-tracker −663.
98 updated repos were measured: 81 grew, 15 shrank, 3 unchanged, net +333,620 lines.

**The 138 new repositories by family:**

    project (named repos)   70
    app-*                   38
    kits                    19
    data (assets, globe)     4
    dumps (backups)          7

**Largest new codebases by lines:** collection1 7,725,587 · nodus 483,149 · volumen 211,934 ·
sorex 100,277 · abhilekh 92,839 · kitbox 65,913 · iamsingle-sfwa-directory 49,971 · INDIA 42,494 ·
sui 32,409 · NIDHI 29,715 · HHMSPHARMA 29,523 · Hellgate 28,364.

**Release movement:** 95 of the 99 updated repositories published a new release. `ai-bridge`
v0.35.0 → v0.48.0, `NEO` → v0.8.4, `HMS` → v0.0.3, `ULTIMATE-WINDOWS-OPTIMIZER` v6.2.0 → v6.5.0,
`All4ONE` → v4.1.0, `HCS` → v1.0.0, `The_Browser` → v0.6.2, `ziptastic` → v1.0.0-class work.

## What I deliberately did not do

- Did not re-classify capabilities for the 138 new repos. The re-check measures size, kits and
  release movement; a full 237-row capability matrix is a new audit, not a diff.
- Did not clone the 11 data repositories (7 `dumps`, `GAMEASSETS`, `GAMEASSETS2`, `LARGE_GLOBE`,
  `corpus-extendum-vault-01`). They hold no application code.
- Did not touch any repository outside `audit`.
- Did not re-read licences for the new repos — `licenseInfo` reports "other" for most of the fleet
  and needs the same hand pass the last audit did.

## Next

- The kit layer needs the same decision it needed in November, now with 27 unused kits instead of
  11. The pattern did not change; it grew.
- The 38 new `app-*` repos share web-kit and export-kit — they are the strongest argument yet for
  the suite work (Section 7 of the report).
- A full capability pass over the 138 new repos, and a licence hand-pass, is the next audit.
