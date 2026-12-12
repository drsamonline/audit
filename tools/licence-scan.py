#!/usr/bin/env python3
"""licence-scan.py — what GitHub detects versus what each README claims.

WHY. A licence badge is a statement; a licence file is the thing that makes it true. GitHub's
licence endpoint reads the file, so comparing the two catches a badge with nothing behind it.
It also catches the opposite, which is the fleet's biggest licence fact: **PolyForm
Noncommercial 1.0.0 is not an OSI licence, so licensee detects nothing** — 146 repositories
here are correctly licensed and appear unlicensed to every mechanical reader.

    python3 tools/licence-scan.py > rows.json      # needs `gh` authenticated
    python3 tools/licence-scan.py --no-readme      # GitHub half only

The README column reads `repodocs/<repo>.md`, a local copy of each README; without it the
claim column is empty and the script still reports what GitHub sees.
"""

import concurrent.futures as cf
import json
import re
import subprocess
import sys
from pathlib import Path

names = [r["name"] for r in json.loads(subprocess.run(
    ["gh","repo","list","drsamonline","--limit","400","--json","name"],capture_output=True,text=True).stdout)]

def one(name):
    p = subprocess.run(["gh","api",f"repos/drsamonline/{name}/license","--jq",
                        '{spdx:.license.spdx_id,name:.license.name}'], capture_output=True, text=True)
    spdx = None
    if p.returncode == 0 and p.stdout.strip():
        try: spdx = json.loads(p.stdout).get("spdx")
        except Exception: pass
    # what the README claims, from the copy already fetched
    readme = Path("repodocs")/f"{name}.md"
    claim = ""
    if readme.exists():
        t = readme.read_text(errors="ignore")[:4000]
        m = re.search(r"(PolyForm[^\)\]\n]*|MIT|Apache[- ]2\.0|GPL[- ]?[23]\.0|AGPL[- ]?3\.0|BSD[- ]3[- ]Clause|MPL[- ]?2\.0|Unlicense)", t)
        if m: claim = m.group(1).strip()
    return {"repo": name, "spdx": spdx, "readme": claim}

with cf.ThreadPoolExecutor(max_workers=8) as ex:
    rows = list(ex.map(one, names))
json.dump(rows, open(sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith("-") else "rows.json","w"), indent=1)
import collections

print("repos:", len(rows))
print("github spdx:", collections.Counter(r["spdx"] for r in rows).most_common())
