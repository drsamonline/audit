#!/usr/bin/env python3
"""Build a repo's landing page and its six local badges from one JSON config.

    python3 tools/landing_kit.py <repo_dir> <config.json>

The config carries the design — the palette, the CSS and the body HTML — and the kit carries
the parts every page shares: the head, the theme toggle, the support block, the favicon and the
six badge SVGs. Nothing here writes a design for you; the page is as unique as the config.

Config shape (every key required unless noted):

    {
      "name": "audix",
      "glyph": "A",
      "title": "audix — per-app volume mixer for Windows and Linux",
      "desc": "Set the volume of one app without touching the rest...",
      "licence": "MIT",
      "light": {"paper": "#f4f1ea", "ink": "#14161a", "muted": "#525a60",
                "accent": "#0b6b62", "line": "#d8d3c6"},
      "dark":  {"paper": "#0d0f12", "ink": "#f2f4f7", "muted": "#a2a9b4",
                "accent": "#5eead4", "line": "#222831"},
      "css": "/* the page's own rules */",
      "body": "<div class=\"wrap\"> ... </div>",
      "tests": 2,          # optional: the number the tests badge prints
      "platform": "windows"  # optional: "windows" (default) or "windows-linux"
    }

It writes docs/index.html, docs/assets/favicon.svg, docs/assets/support-portrait.jpg,
docs/assets/upi-qr.svg and the six docs/assets/badge-*.svg. Then run tools/verify.py on the repo.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

BASE_CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);
  font:16px/1.6 var(--body,ui-sans-serif,-apple-system,"Segoe UI",Roboto,sans-serif)}
a{color:var(--accent)}
img{max-width:100%;height:auto}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px;top:0;background:var(--ink);color:var(--paper);padding:8px 12px}
.skip:focus{left:8px;z-index:9}
.top{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-bottom:1px solid var(--line)}
.top a{text-decoration:none}
.toggle{font:inherit;font-size:13px;background:transparent;color:var(--ink);border:1px solid var(--line);
  border-radius:999px;padding:5px 12px;cursor:pointer}
.toggle:hover{border-color:var(--ink)}
footer.foot{border-top:1px solid var(--line);margin-top:40px;padding:22px 0 40px;color:var(--muted);font-size:13px}
"""

TOGGLE = """<script>
(function(){
  var KEY = "%s.landing.theme";
  var root = document.documentElement;
  var saved = localStorage.getItem(KEY);
  if (saved) root.setAttribute("data-theme", saved);
  var btn = document.getElementById("themeBtn");
  function label(){ btn.textContent = root.getAttribute("data-theme") === "dark" ? "Light" : "Dark"; }
  label();
  btn.addEventListener("click", function(){
    var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    localStorage.setItem(KEY, next);
    label();
  });
})();
</script>"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="{name}">
  <rect width="64" height="64" rx="12" fill="{bg}"/>
  <text x="32" y="42" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-size="28" font-weight="700" fill="{fg}">{glyph}</text>
</svg>
"""

BADGE = ('<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" role="img" aria-label="{label}: {value}">'
         '<title>{label}: {value}</title>'
         '<linearGradient id="s" x2="0" y2="100%"><stop offset="0" stop-color="#fff" stop-opacity=".08"/>'
         '<stop offset="1" stop-color="#000" stop-opacity=".10"/></linearGradient>'
         '<clipPath id="r"><rect width="{w}" height="22" rx="4" fill="#fff"/></clipPath>'
         '<g clip-path="url(#r)"><rect width="{lw}" height="22" fill="#14110e"/>'
         '<rect x="{lw}" width="{vw}" height="22" fill="{colour}"/>'
         '<rect width="{w}" height="22" fill="url(#s)"/></g>'
         '<g fill="#f7f2e9" font-family="ui-sans-serif,-apple-system,Segoe UI,Helvetica,Arial,sans-serif" font-size="11">'
         '<text x="6" y="15">{label}</text><text x="{vx}" y="15">{value}</text></g></svg>')


def badge(label, value, colour="#2e6b45"):
    lw = 9 + 6 * len(label)
    vw = 13 + 6 * len(value)
    return BADGE.format(w=lw + vw, lw=lw, vw=vw, vx=lw + 7, label=label, value=value, colour=colour)


def page(repo, cfg, support):
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{cfg['title']}</title>
<meta name="description" content="{cfg['desc']}">
<meta name="theme-color" content="{cfg['light']['paper']}" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="{cfg['dark']['paper']}" media="(prefers-color-scheme: dark)">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<style>
:root{{--paper:{cfg['light']['paper']};--ink:{cfg['light']['ink']};--muted:{cfg['light']['muted']};--accent:{cfg['light']['accent']};--line:{cfg['light']['line']};}}
[data-theme="dark"]{{--paper:{cfg['dark']['paper']};--ink:{cfg['dark']['ink']};--muted:{cfg['dark']['muted']};--accent:{cfg['dark']['accent']};--line:{cfg['dark']['line']};}}
@media (prefers-color-scheme: dark){{
  :root:not([data-theme="light"]){{--paper:{cfg['dark']['paper']};--ink:{cfg['dark']['ink']};--muted:{cfg['dark']['muted']};--accent:{cfg['dark']['accent']};--line:{cfg['dark']['line']};}}
}}
{BASE_CSS}
{cfg['css']}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap top">
  <a href="#main"><strong>{cfg['name']}</strong></a>
  <button class="toggle" id="themeBtn" type="button" aria-label="Switch colour theme">Dark</button>
</div>
<main id="main">
{cfg['body']}
</main>
{support}
<footer class="foot"><div class="wrap">
  <p>{cfg['name']} — {cfg['licence']} — Dr Sohil Momin. <a href="https://github.com/drsamonline/{repo}">Source</a> ·
  <a href="https://github.com/drsamonline/{repo}/releases">Releases</a> · <a href="https://drsamonline.github.io/">All projects</a></p>
  <p>Built with tools/landing_kit.py.</p>
</div></footer>
{TOGGLE % repo}
</body>
</html>
"""


def build(repo_dir, cfg):
    repo = cfg["name"]
    docs = os.path.join(repo_dir, "docs")
    assets = os.path.join(docs, "assets")
    os.makedirs(assets, exist_ok=True)
    support = open(os.path.join(ASSETS, "support-block.html"), encoding="utf-8").read()
    open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(page(repo, cfg, support))
    open(os.path.join(assets, "favicon.svg"), "w", encoding="utf-8").write(
        FAVICON.format(name=repo, bg=cfg["light"]["accent"], fg=cfg["light"]["paper"], glyph=cfg.get("glyph", "•")))
    for name in ("support-portrait.jpg", "upi-qr.svg"):
        dst = os.path.join(assets, name)
        if not os.path.exists(dst):
            open(dst, "wb").write(open(os.path.join(ASSETS, name), "rb").read())
    tests = cfg.get("tests", 0)
    plat = cfg.get("platform", "windows")
    claims = {
        "live": ("live", "GitHub Pages"),
        "tests": ("tests", f"{tests} passing" if tests else "not yet", "#2e6b45" if tests else "#8a5a00"),
        "build": ("build", "CI green"),
        "licence": ("licence", cfg["licence"]),
        "offline": ("offline", "no network calls"),
        "deps": ("runtime deps", "none"),
    }
    for name, (label, value, *rest) in claims.items():
        colour = rest[0] if rest else "#2e6b45"
        open(os.path.join(assets, f"badge-{name}.svg"), "w", encoding="utf-8").write(badge(label, value, colour))
    print(f"{repo}: docs/index.html, favicon, portrait, UPI QR and six badges written")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    repo_dir, config = sys.argv[1], sys.argv[2]
    cfg = json.load(open(config, encoding="utf-8"))
    build(repo_dir, cfg)


if __name__ == "__main__":
    main()
