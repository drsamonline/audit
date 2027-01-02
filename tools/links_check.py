#!/usr/bin/env python3
"""Check that every local href/src in a repo's docs/ pages resolves.

    python3 tools/links_check.py ~/code            # every repo under the directory
    python3 tools/links_check.py path/to/repo      # one repo

verify.py checks images; this checks the links too. Two landing pages linked `docs/SPEC.md` from
inside `docs/`, which resolves to `docs/docs/SPEC.md` — a 404 the gate did not see.
"""
import os
import re
import sys

PAT = re.compile(r'(?:href|src)="([^"#?:]+)"')


def check(repo):
    broken = []
    docs = os.path.join(repo, "docs")
    for root, _dirs, files in os.walk(docs):
        for f in files:
            if not f.endswith((".html", ".htm")):
                continue
            page = os.path.join(root, f)
            body = open(page, encoding="utf-8", errors="ignore").read()
            for m in PAT.finditer(body):
                target = m.group(1)
                if target.startswith(("http", "//", "mailto:", "data:", "upi:", "#")):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(root, target))):
                    broken.append((os.path.relpath(page, repo), target))
    return broken


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    repos = [root] if os.path.isdir(os.path.join(root, "docs")) else [
        os.path.join(root, d) for d in sorted(os.listdir(root)) if os.path.isdir(os.path.join(root, d))
    ]
    bad = 0
    for r in repos:
        b = check(r)
        for page, target in b:
            print(f"BROKEN {os.path.basename(r)}: {page} -> {target}")
        bad += len(b)
    print(f"{len(repos)} repos, {bad} broken local links")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
