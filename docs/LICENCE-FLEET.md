# Licence state of the fleet — measured, not assumed

Generated 2026-12-11 by `tools/licence-scan.py` over **214** repositories. Two independent readings per repo: the licence GitHub detects from the repository's own licence file (`/repos/{owner}/{repo}/license`), and what the README claims.

## The cross-tab

| README claims | GitHub detects | repos |
|---|---|---:|
| PolyForm-NC | undetected | 146 |
| — | undetected | 33 |
| MIT | MIT | 11 |
| — | no file | 9 |
| — | MIT | 8 |
| MIT | undetected | 2 |
| — | GPL-3.0 | 2 |
| PolyForm-NC | no file | 2 |
| GPL-2.0 | undetected | 1 |

## What the numbers mean

**PolyForm Noncommercial 1.0.0 is invisible to GitHub.** 146 repos claim it and GitHub detects nothing, because licensee only identifies OSI/SPDX-recognised licences. The file is there and the licence is valid; what is lost is every mechanical reader — GitHub's licence filter and badge, dependency scanners, and a visitor glancing at the sidebar that says nothing. That is a discoverability cost, not a legal one, and it is the single largest licence fact in this fleet.

**2 repos claim a licence with no file behind the claim:** GAMEASSETS, GAMEASSETS2. This one *is* legal: a README badge is a statement, and nothing enforces it.

**2 repos claim MIT and GitHub cannot detect it:** Matneo, nodus. Either the file is absent or its text is not the canonical MIT text; both are one-file fixes.

**11 repos have no licence file at all:** collection1, dumps-5, dumps-4, GAMEASSETS, GAMEASSETS2, corpus-extendum-vault-01, iamsingle-sfwa-directory, Single-File-Web-Apps, dumps-3, dumps-6, dumps-2.

`collection1` is the one that needs a decision rather than a file: it holds 27,543 files of upstream third-party source under their own licences. It should carry a NOTICE explaining that, because a missing LICENSE on a vendored collection reads as a claim of ownership.

## How to read a row

| Reading | Means |
|---|---|
| PolyForm-NC → undetected | correct licence, invisible to GitHub — expected, not a defect |
| claim → no file | a badge with nothing behind it — a defect |
| MIT → undetected | file missing or non-canonical — a defect |
| — → MIT | a licence file nobody mentions — harmless, worth a README line |
| — → no file | no licence at all — a decision, not an oversight to fix blindly |

## Reproduce

```sh
python3 tools/licence-scan.py > /tmp/lic_rows.json
```

The script needs `gh` authenticated and a local copy of each README (`repodocs/<repo>.md`) for the claim column; without the READMEs it still reports the GitHub half.

## Measurement stability — the endpoint is not deterministic

The same scan run twice on 2026-12-11 disagreed on **8 of 214** repositories:

| repo | run 1 | run 2 |
|---|---|---|
| dashboard | MIT | undetected |
| faztest-fast-file-forge | MIT | undetected |
| registry | undetected | MIT |
| HHMSPHARMA | undetected | no file |
| collection1 | no file | undetected |
| + 3 more | | |

So GitHub's licence detection caches and expires: a repo can report MIT on one call and
nothing on the next. Two consequences for this report:

1. **A single row is not evidence.** The 146 "PolyForm, undetected" figure is stable because
   that is structural (licensee has no PolyForm matcher); the individual MIT rows are not.
2. **A verdict on any single repo needs a second reading.** `tools/licence-scan.py` run twice
   and diffed is the honest way to call one repo unlicensed — not one call.

The defects named above were each confirmed against a second source (the repository's own
file list), not taken from a single endpoint response.
