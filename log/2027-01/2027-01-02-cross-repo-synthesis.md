# 2027-01-02 — Cross-repo synthesis over the 41 new repos

## What I looked at

The 41 repos pushed on 2027-01-01, after the pages, Linux and docs passes: dependency lists,
function names across every `.rs` file, the bodies of the functions that repeat, and the fleet's
kit repos (to see whether there was anything to adopt — there is not; every kit is JavaScript).

## What the measurement says

- `apply_theme` is byte-identical in **28 of 29** eframe apps; `run_gui` in 29,
  `attach_parent_console` in 9, `poll_worker` in 7.
- The six 1.0.0 utilities share the `state.rs` shape (sanitize, is_test_mode, state_file_path,
  load_state, save_state) with different bodies.
- No Rust kit exists in the fleet to adopt.

## What I wrote

`reports/2027-01-cross-repo-synthesis/README.md` — the measurements, five things the repos can
give each other (egui-kit, winstate, print_json, the landing kit, the omnishell overlaps) and a
proposed order of work. No code changed in this pass.

## Evidence

    reports/2027-01-cross-repo-synthesis/README.md
