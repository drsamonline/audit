# 2027-01-02 — Unwrap pass: 96 production unwraps down to 63

## What I looked at

The PLAN.md of every repo says "N `.unwrap()` calls in the source". That number counted every
unwrap in the tree, tests included. Split by `#[cfg(test)]`:

    386 total unwraps across 24 repos
     96 in production code (six repos: omnishell 57, drvscan 17, portlock 14, apvm 5, restx 2, noor 1)
    290 in tests, which is where an unwrap belongs

## What I changed

- **portlock (14) and drvscan (17):** every one was `println!("{}", serde_json::to_string_pretty(&x).unwrap())`.
  A new helper `print_json<T: serde::Serialize>(value: &T)` prints the JSON or writes the error to
  stderr — no panic. 31 call sites replaced.
- **restx (2):** `chars.next().unwrap()` after a `peek()` that already proved a character exists —
  now `if let Some(c) = chars.next()`.
- All three green on the Windows and ubuntu CI jobs.

## Left

    omnishell  57   RefCell borrows, Mutex locks, fixed-size try_into() — each needs a decision
                    about what the fallback is, so they are not a mechanical replace
    apvm        5   CString::new("literal") — infallible, would only change wording
    noor        1   roots.as_ref().unwrap() after the pack is loaded

The per-repo PLAN.md still carries the old total (it counted tests); the corrected split is here.
