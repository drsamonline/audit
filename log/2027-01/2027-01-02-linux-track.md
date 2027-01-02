# 2027-01-02 — Linux track: the 29 eframe apps build, test and screenshot on Linux

## What I did

- Added an `ubuntu-latest` job beside the Windows one in the CI of the 29 eframe apps:
  apt installs the egui libraries (libxkbcommon, libxcb-*, libgtk-3-dev, pkg-config), then
  `cargo check --workspace --all-targets`, `cargo test --workspace`, `cargo build --release`.
- **All 29 green.** So the claim "Targets: Windows 10/11 & Linux" in each SPEC is now measured,
  not assumed.
- Two real Linux bugs fell out and were fixed:
  - snipr — `runs_shell_in_memory_via_stdin` ran a PowerShell line; the Python runner called
    `python`, which is not there on Linux. Fixed: `python3` off Windows and a POSIX shell line
    in the test.
  - xtr — `sanitize_entry_path` let `C:\Windows\System32\x.dll` through on Linux, where a drive
    letter is just a name. Fixed: drive-letter and absolute prefixes are rejected on every
    platform.
- A screenshot step runs the release binary under Xvfb (`LIBGL_ALWAYS_SOFTWARE=1`), takes the
  root window with ImageMagick, trims it, and uploads `linux-screenshot` as an artifact.
  All 29 produced a real window; the PNGs (13–127 KB) are committed as
  `docs/assets/app-desktop.png` and shown on each landing page.
- Gate: 53 checks · 0 failed per repo (7 warnings: the app-shaped ones a desktop app cannot meet).

## Evidence

    gh run list -> 29 of 29 linux-build-test success
    docs/assets/app-desktop.png in the 29 repos

## Still open

- Linux release artifact (tar.gz) on each release, and a Linux line in the README.
- the-elder-crypts and tp-radio already build on ubuntu (node / make); the 10 Windows-only
  repos have no Linux job by design.
