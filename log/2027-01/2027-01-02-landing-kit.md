# 2027-01-02 — The landing kit committed to tools/

The 41 landing pages were built with a throwaway generator. `tools/landing_kit.py` is that
generator, committed: one JSON config in (palette, CSS, body HTML, licence, tests), and out come
`docs/index.html`, the favicon, the support block, the portrait, the UPI QR and the six badge
SVGs. `tools/assets/` carries the three shared files.

Tested on a throwaway directory: the page and the badges are written and `tools/verify.py`
passes every check that does not depend on a README.

Usage:

    python3 tools/landing_kit.py <repo_dir> <config.json>
    python3 tools/verify.py <repo_dir>
