# 2027-01-02 — The claims gate: 39 of 41 repos now state a number their suite prints

## What I did

- **29 eframe apps**: `tools/claims_runner.sh` sums the `test result:` lines of `cargo test`
  into one `N passed`; `GATE.json` names the runner; the README states the count; the ubuntu CI
  job runs `node gate-kit.js claims`. All 29 green.
- **10 Windows-only Rust repos** (droidctl, drvscan, jetcopy, pkgwatch, portlock, traymini,
  apvm, wvm, omnishell, noor): the same runner in Node (`tools/claims_runner.cjs`) — the first
  attempt passed the command through an env var, which cmd.exe on a Windows runner cannot read
  and every one of the ten failed; the command now lives in the script. All 10 green after that.
- **omnishell's count was wrong**: the README said 67 passed, `cargo test` printed 60. The README
  now says 60, which is what its badge said all along.

## Not adopted

- the-elder-crypts (vitest; the README states no count) and tp-radio (C; `make check` is the
  self-test) — 2 of 41.

## Evidence

    gh run list -> 39 of 39 Rust repos green with the claims step
    reports/2027-01-cross-repo-synthesis/gate-kit.md

## The last two

- **the-elder-crypts:** `npx vitest run` locally printed `Tests 221 passed (70 files)`, so the
  README now states 221. Its first CI run failed with "require is not defined in ES module
  scope" — the repo is `"type": "module"`, so the workflow fetches gate-kit as `gate-kit.cjs`.
  Green.
- **tp-radio:** `tools/claims_runner.sh` runs `make -C langs/linux check` and prints `1 passed`;
  the C edition has no test framework and the self-check is one assertion. Green.

**41 of 41 pass the claims gate.**
