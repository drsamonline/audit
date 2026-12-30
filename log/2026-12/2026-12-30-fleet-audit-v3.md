# 2026-12-30 — Fleet audit v3: the 138 new repositories compared

## What I looked at

The 138 repositories added since the 3 November audit, inside the 237 the account now holds.
225 code repositories cloned at depth 1 and scanned; 11 data repositories (7 `dumps`, GAMEASSETS
×2, LARGE_GLOBE, corpus-extendum-vault-01) deliberately not cloned.

    measure              3 Nov        30 Dec
    repositories         100          237
    cloned + scanned     100          225
    lines of app code    4,356,863    14,279,486
    named code units     9,026        23,922
    shared kits          18           39
    kits with an adopter 7            12
    kits with none       11           27

## What was wrong

Nothing was wrong — the November report simply stopped at 100 repositories and the fleet grew to
237. What the new 138 show:

- **The audit's diagnosis was acted on, then not adopted.** Nineteen new kits exist for the exact
  duplications November named — sw-kit (a measurement on 14 December found sw.js hand-written in
  100 repositories across 113 builds), i18n-kit (the trilingual tables), test-kit, form-kit,
  widgets-kit, tokens-kit. One of the 19 has an adopter (test-kit, by three other kits). No
  application uses any of them.
- **The clinical family doubled.** UniRep, remedy-finder, Repertorium-Publicum, Homeopathy,
  HHMSPHARMA, abhilekh, ClinicDesk, DayDoc, app-opd-register. HHMSPHARMA is a second LAN hospital
  system, in Python, next to HMS.
- **The app factory exists.** KILN compiles a spec into one working offline app; forge plans 37 of
  them; app-builder packages EXE/APK. That is how the 38 `app-*` repositories were made.
- **NIDHI uses seven kits** — the most of any repository, and three of them (case-kit, srs-kit,
  ml-kit) were unused in November.

## What I changed

    reports/2026-12-fleet-audit-v3/fleet-audit-v3-addendum.docx   11 pages, 8 tables
    reports/2026-12-fleet-audit-v3/fleet-inventory.xlsx           +3 sheets (Dec new repos, Kits v3, Fleet v3)
    reports/2026-12-fleet-audit-v3/README.md                      summary

No repository outside `audit` was touched.

## Evidence

    new 138 = 38 app-* + 19 kits + 70 projects + 4 data + 7 dumps
    38 app-*: avg 2,392 LOC, 81 units, 37 of 38 use web-kit and export-kit
    new kits: 19, adopters 1 (test-kit → badge-kit, gate-kit, sw-kit)
    kits unused now: 27 (was 11)
    renamed: kent-repertory-explorer → Repertorium-Publicum
    archived: smartnote-scheduler, motion-kit, compress-kit, optical-kit
    recommendations taken: TOOLWORKS, kitbox, trestle, repertory-kit/srs-kit/ml-kit adopted,
                            compress-kit archived
    reversed: optical-kit was "keep" and is archived

## What I deliberately did not do

- Did not fill the 19-column capability matrix for the 138 new repositories. This addendum measured
  size, kits, clusters and suites; the full matrix is the next audit.
- Did not re-read licences for the new repositories.
- Did not clone the 11 data repositories.

## Next

1. Adopt or delete the 27 unused kits.
2. Wire gate-kit into the 38 app-* repositories first.
3. Pick one hospital backend — HMS or HHMSPHARMA.
4. Full capability pass over the 138.
