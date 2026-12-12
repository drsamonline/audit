#!/usr/bin/env python3
"""Does the fleet still work? Ask it, weekly, and fail loudly if not.

Three questions, because these are the three ways this fleet has actually broken:

  1. Is every scheduled job green, and recent?   refresh.yml died on exit 126 and
     nobody knew for a day. A cron that has not run inside its window is a fault
     even if its last run said success.

  2. Is every generated file fresh?              data.json, inventory.json,
     repos.json and posts.json are all rebuilt by scheduled jobs. If a job fails,
     the file stays old and every page built from it lies quietly.

  3. Are the artefacts what we think they are?    an APK with no icon, a page with
     no download link.

Writes docs/health.json and docs/index.html so the answer is a URL, not a log.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

OWNER = "drsamonline"
NOW = datetime.now(timezone.utc)

# generated file -> (repo, path, max age in hours, where the timestamp lives)
# max age is the job's own cadence plus a day of grace. The fleet moved from
# daily to weekly, so these are not 24h any more - a weekly file at 48h old is
# perfectly healthy, and calling it stale would train everyone to ignore this page.
GENERATED = [
    ("dashboard", "data.json", 24 * 8, "generated_at"),          # weekly, Tue 03:47
    ("control-panel", "docs/inventory.json", 24 * 8, None),      # weekly, Tue 06:00
    ("drsamonline.github.io", "repos.json", 24 * 17, None),      # twice monthly
    ("Matneo", "docs/data/posts.json", 24 * 8, "generated"),     # weekly, Tue 04:12
    ("drsamonline.github.io", "kits/index.html", 24 * 60, None), # static, edited by hand
]


LAST_ERR = ""


def gh(path, accept=None):
    """One authenticated GET. Returns parsed JSON, or None, recording WHY it failed.

    "unknown" on its own is useless: it cannot tell a missing permission from a
    missing repository, and those need different fixes.
    """
    global LAST_ERR
    LAST_ERR = ""
    cmd = ["gh", "api", path]
    if accept:
        cmd += ["-H", "Accept: " + accept]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
        if out.returncode != 0:
            err = (out.stderr or "").strip().splitlines()
            LAST_ERR = err[0][:160] if err else "gh exited %d" % out.returncode
            return None
        if not out.stdout.strip():
            LAST_ERR = "empty response"
            return None
        return json.loads(out.stdout)
    except Exception as exc:
        LAST_ERR = "%s: %s" % (type(exc).__name__, exc)
        return None


def age_hours(iso):
    if not iso:
        return None
    try:
        t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except Exception:
        return None
    return (NOW - t).total_seconds() / 3600.0


def scheduled_workflows():
    """Every scheduled workflow, taken from the control panel's own inventory."""
    data = contents_json("control-panel", "docs/inventory.json")
    if data is None:
        return [], ("inventory.json unreadable - cannot enumerate schedules (%s)"
                    % (LAST_ERR or "no content and no raw form"))

    found = []
    for repo in data.get("repos", []):
        name = repo.get("repo") or repo.get("name")
        for wf in repo.get("workflows", []) or []:
            trg = wf.get("triggers") or {}
            crons = trg.get("crons") or []
            events = [e.lower() for e in (trg.get("events") or [])]
            if crons or "schedule" in events:
                # The cron comes along: staleness has to be measured against the
                # cadence the workflow declares, not against a guess.
                found.append((name, wf.get("file") or wf.get("name"), crons))
    return found, ""


def cron_gap_days(crons):
    """The longest gap between runs a cron schedule implies, in days.

    A flat "9 days is stale" is right for a weekly job and wrong for a fortnightly
    one: store-images runs on the 1st and the 16th, so on the 10th it is nine days
    old, perfectly on time, and reported stale. A monitor that cries wolf on a
    healthy job teaches everyone to ignore the page.
    """
    gaps = []
    for c in crons or []:
        parts = str(c).split()
        if len(parts) < 5:
            continue
        dom, dow = parts[2], parts[4]
        if dom != "*":
            days = []
            for tok in dom.split(","):
                head = tok.split("-")[0].split("/")[0]
                if head.isdigit():
                    days.append(int(head))
            days = sorted(set(days))
            if len(days) >= 2:
                gaps.append(max(b - a for a, b in zip(days, days[1:])))
                gaps.append(days[0] + 30 - days[-1])   # across the month boundary
            elif len(days) == 1:
                gaps.append(30)
        elif dow != "*":
            gaps.append(7)
        else:
            gaps.append(1)
    return max(gaps) if gaps else 7


def check_schedules(pairs):
    rows = []
    for pair in pairs:
        repo, wf = pair[0], pair[1]
        crons = pair[2] if len(pair) > 2 else []
        if not repo or not wf:
            continue
        fname = str(wf).split("/")[-1]
        runs = gh(f"/repos/{OWNER}/{repo}/actions/workflows/{fname}/runs?per_page=1")
        if not runs or not runs.get("workflow_runs"):
            rows.append({"repo": repo, "workflow": fname, "state": "unknown",
                         "detail": LAST_ERR or "no runs visible"})
            continue
        r = runs["workflow_runs"][0]
        conclusion = r.get("conclusion") or r.get("status") or "unknown"
        if conclusion in ("in_progress", "queued", "waiting", "requested", "pending"):
            rows.append({"repo": repo, "workflow": fname, "state": "running",
                         "conclusion": conclusion, "age_hours": 0,
                         "run_url": r.get("html_url")})
            continue
        age = age_hours(r.get("created_at"))
        # Stale means "older than this workflow's own cadence, plus a day of grace".
        # A weekly job is allowed 8 days; a fortnightly one, 16.
        gap = cron_gap_days(crons)
        limit = 24 * (gap + 1)
        stale = age is not None and age > limit
        state = "ok"
        if conclusion not in ("success", "cancelled"):
            state = "failing"
        elif stale:
            state = "stale"
        rows.append({"repo": repo, "workflow": fname, "state": state,
                     "conclusion": conclusion,
                     "age_hours": round(age, 1) if age is not None else None,
                     "max_age_hours": limit, "cadence_days": gap,
                     "run_url": r.get("html_url")})
    return rows


def contents_text(repo, path):
    """A file from the contents API, whether or not GitHub inlined it.

    The contents API inlines a file only up to 1 MB. Past that it answers with the
    envelope and NONE of the file:

        {"size": 1197832, "encoding": "none", "content": ""}

    `control-panel/docs/inventory.json` crossed that line, and decoding "" raised, so
    the health page said "inventory.json unparseable" and published
    `"schedules": []` - the nightly gate then had nothing to say about the 66
    scheduled workflows it exists to watch, and the one job whose whole purpose is to
    notice a dead schedule was itself blind (2026-12-12: size 1,197,832, encoding
    "none", content length 0; the same path with `Accept: application/vnd.github.raw`
    returns the file and 66 schedules).

    Returns the text, or None when it genuinely could not be read.
    """
    d = gh(f"/repos/{OWNER}/{repo}/contents/{path}")
    if not d:
        return None
    if (d.get("encoding") or "").lower() != "none" and d.get("content"):
        import base64
        try:
            return base64.b64decode(d["content"]).decode("utf-8", "replace")
        except Exception:
            return None
    raw = gh(f"/repos/{OWNER}/{repo}/contents/{path}",
             accept="application/vnd.github.raw")
    if isinstance(raw, str):
        return raw
    # gh api parses JSON when it can, so a raw JSON file may arrive already parsed.
    if raw is not None:
        return json.dumps(raw)
    return None


def contents_json(repo, path):
    text = contents_text(repo, path)
    if text is None:
        return None
    try:
        return json.loads(text)
    except Exception:
        return None


def check_generated():
    rows = []
    for repo, path, max_age, field in GENERATED:
        text = contents_text(repo, path)
        if text is None:
            rows.append({"repo": repo, "path": path, "state": "missing", "age_hours": None})
            continue
        age = None
        if field:
            try:
                age = age_hours(json.loads(text).get(field))
            except Exception:
                age = None
        if age is None:
            commits = gh(f"/repos/{OWNER}/{repo}/commits?path={path}&per_page=1")
            if commits:
                age = age_hours(commits[0]["commit"]["committer"]["date"])
        state = "ok"
        if age is None:
            state = "unknown"
        elif age > max_age:
            state = "stale"
        rows.append({"repo": repo, "path": path, "state": state,
                     "age_hours": round(age, 1) if age is not None else None,
                     "max_age_hours": max_age})
    return rows


def render(schedules, generated, notes):
    bad = [r for r in schedules if r["state"] in ("failing", "stale")] + \
          [r for r in generated if r["state"] in ("stale", "missing")]
    blind = [r for r in schedules if r["state"] == "unknown"]
    if bad:
        verdict = "attention" if len(bad) < 4 else "degraded"
    elif blind:
        # A check that cannot see a job is not a check that passed it. Saying
        # "healthy" while blind is the exact failure this page exists to prevent.
        verdict = "attention"
    else:
        verdict = "healthy"
    colour = {"healthy": "#16a34a", "attention": "#d97706", "degraded": "#dc2626"}[verdict]

    def row_sched(r):
        state = r["state"]
        dot = {"ok": "#16a34a", "failing": "#dc2626", "stale": "#d97706",
               "running": "#2563eb"}.get(state, "#64748b")
        age = ("%.1f h ago" % r["age_hours"]) if r.get("age_hours") is not None else "-"
        # Every row on this page must render, whatever kind it is: a row type that
        # cannot be drawn takes the whole health page down, and this page is the only
        # thing that notices a dead schedule.
        label = r.get("workflow") or r.get("path") or "unknown"
        link = ('<a href="%s">%s</a>' % (r["run_url"], label)) if r.get("run_url") else label
        detail = (" <span style='color:#9aa3b2;font-size:11.5px'>%s</span>"
                  % r["detail"][:70]) if r.get("detail") else ""
        return ("<tr><td><span style='color:%s'>●</span> %s</td><td>%s</td><td>%s%s</td><td>%s</td></tr>"
                % (dot, r["repo"], link, state, detail, age))

    def row_gen(r):
        state = r["state"]
        dot = {"ok": "#16a34a", "stale": "#d97706", "missing": "#dc2626"}.get(state, "#64748b")
        age = ("%.1f h" % r["age_hours"]) if r.get("age_hours") is not None else "-"
        return ("<tr><td><span style='color:%s'>●</span> %s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                % (dot, r["repo"], r["path"], state, age))

    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fleet health - drsamonline</title>
<style>
  :root{--bg:#0f1115;--card:#171a21;--ink:#e7e9ee;--mut:#9aa3b2;--line:#252a34}
  @media (prefers-color-scheme: light){:root{--bg:#f7f8fa;--card:#fff;--ink:#141821;--mut:#5b6472;--line:#e2e6ee}}
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
  .wrap{max-width:880px;margin:0 auto;padding:38px 20px 64px}
  h1{font-size:1.5rem;margin:0 0 4px}
  .sub{color:var(--mut);font-size:13px;margin:0 0 22px}
  .pill{display:inline-block;padding:8px 16px;border-radius:999px;font-weight:700;color:#08130c;background:%s}
  h2{font-size:11px;text-transform:uppercase;letter-spacing:.13em;color:var(--mut);margin:30px 0 8px}
  table{width:100%%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
  th,td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);font-size:13.5px}
  th{font-size:11px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut)}
  tr:last-child td{border-bottom:none}
  a{color:#a78bfa;text-decoration:none} a:hover{text-decoration:underline}
  .note{color:var(--mut);font-size:13px;margin-top:22px}
</style></head><body><div class="wrap">
<h1>Fleet health</h1>
<p class="sub">Checked %s UTC &middot; %d scheduled jobs &middot; %d generated files%s</p>
<p><span class="pill">%s</span></p>
%s
<h2>Scheduled jobs</h2>
<table><thead><tr><th>Repo</th><th>Workflow</th><th>State</th><th>Last run</th></tr></thead><tbody>
%s
</tbody></table>
<h2>Generated files</h2>
<table><thead><tr><th>Repo</th><th>File</th><th>State</th><th>Age</th></tr></thead><tbody>
%s
</tbody></table>
<p class="note">A scheduled job that has not run inside its window is a fault even when its last run
succeeded &mdash; that is how a dead cron stays invisible. Generated files are checked the same way:
if the job that rebuilds one fails, the file stays old and every page built from it is quietly wrong.</p>
</div></body></html>""" % (
        colour, NOW.strftime("%Y-%m-%d %H:%M"), len(schedules), len(generated),
        (" &middot; <b>%d unchecked</b>" % len(blind)) if blind else "",
        verdict.upper(),
        ("<p class='note'>%s</p>" % "; ".join(notes)) if notes else "",
        "".join(row_sched(r) for r in schedules) or "<tr><td colspan=4>none found</td></tr>",
        "".join(row_gen(r) for r in generated) or "<tr><td colspan=4>none found</td></tr>",
    ), verdict, bad, blind



def check_release_assets():
    """A latest release with no assets breaks every /releases/latest/download link.

    THE FAILURE THIS EXISTS FOR. Every app landing page links its binaries as
    /releases/latest/download/<app>.apk. That resolves only while the LATEST release
    carries assets - so publishing a versioned release without them silently 404s the
    download button, with nothing red anywhere. On 2026-11-11 a batch of versioned
    releases did exactly that: 25 repositories, 45 links, found by the owner clicking
    one. A check that reads the releases and compares them is the only thing that
    would have caught it.
    """
    out = []
    data = contents_json("control-panel", "docs/inventory.json")
    if data is None:
        return []
    for r in data.get("repos", []):
        n = r.get("repo") if isinstance(r, dict) else r
        rel = gh(f"/repos/{OWNER}/{n}/releases?per_page=20")
        if not isinstance(rel, list) or not rel:
            continue
        latest = next((x for x in rel if not x.get("prerelease") and not x.get("draft")), None)
        if not latest or latest.get("assets"):
            continue
        donor = next((x for x in rel if x.get("assets")), None)
        if donor:
            # `workflow` is what the page renders as the link text, and these rows never
            # had one: they were appended to the same list as the scheduled-workflow rows,
            # so the first release finding crashed the renderer with KeyError 'workflow'.
            # That could not happen while the inventory read was broken and the list was
            # always empty (found 2026-12-12, immediately after the 1 MB fix).
            out.append({"repo": n, "workflow": "releases/latest/download",
                        "latest": latest["tag_name"],
                        "assets_live_on": donor["tag_name"],
                        "detail": "the latest release carries no files; the binaries are on "
                                  "%s, so every /releases/latest/download link 404s" % donor["tag_name"],
                        "conclusion": "the latest release carries no files; the binaries are on "
                                      "%s, so every /releases/latest/download link 404s" % donor["tag_name"],
                        "state": "failing"})
    return out

def main():
    notes = []
    pairs, err = scheduled_workflows()
    if err:
        notes.append(err)
    schedules = check_schedules(pairs)
    generated = check_generated()
    # a broken download link is invisible everywhere else: no red build, no failing test
    schedules += check_release_assets()

    page, verdict, bad, blind = render(schedules, generated, notes)
    if blind and not bad:
        notes.append("%d scheduled job(s) could not be checked: the token cannot read their "
                     "Actions runs (they live in private repositories). Add AUDIT_TOKEN to this "
                     "repository's secrets for full coverage." % len(blind))
    os.makedirs("docs", exist_ok=True)
    with open("docs/index.html", "w") as fh:
        fh.write(page)
    with open("docs/health.json", "w") as fh:
        json.dump({"checked_at": NOW.isoformat(), "verdict": verdict,
                   "schedules": schedules, "generated": generated, "notes": notes},
                  fh, indent=1)

    print("verdict: %s | scheduled: %d | generated: %d | problems: %d"
          % (verdict, len(schedules), len(generated), len(bad)))
    for r in bad:
        print("  PROBLEM", r)
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
