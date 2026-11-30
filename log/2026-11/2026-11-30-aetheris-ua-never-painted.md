# Aetheris — three elements the UA stylesheet never paints were laid out

**Date:** 2026-11-30 · **Repo:** `drsamonline/The_Browser` · **Commit:** `33992411` · **Row:** 0.29

## Defect

`LayoutTreeBuilder::display_for` (`src/rendering/layout.cpp`) holds the engine's list of elements that are never
painted. It named `head`, `title`, `meta`, `link`, `style`, `script`, `base` and `noscript`, but not `param`,
`rp` or `noframes`. Those three are `display: none` in the UA stylesheet, so the engine built boxes for them and
laid their contents out as text — text that no browser paints.

## Upstream, read first

`Libraries/LibWeb/CSS/Default.css:320-322` lists `noframes, param, rp, script, style, template, title` with the
other `display: none` elements.

The engine's list is deliberately a **superset**: `head`, `meta`, `link`, `base` and `noscript` stay in it
because this engine builds their boxes where upstream does not.

**`<template>` is not added.** The parser already drops it, so it never reaches layout; listing it here would be
a second mechanism for something already handled, and would hide a future parser regression from the fixture
that should catch it.

## `param` is a void element, and that shapes the test

Text written after `<param>` is a **sibling** of it, not its content, so hiding the element cannot hide that
text. A fixture that put `NEVERPAINTED` inside `<param>` and expected it to vanish would be testing the parser's
void-element rule, not this row — that mistake was made and corrected. The fixture therefore covers `rp` and
`noframes`, which are normal elements and do hold content; the `param` half is covered by the rule alone.

## Evidence

- Fixture in `Tests/AetherisRendering/TestAdvancedLayout.cpp`: `aaa<rp>NEVERPAINTED</rp>bbb` in a 300px
  container, and the same with `noframes`, walking the layout tree for the text fragment.
- **Proof both ways:** with the rule the fixture passes; with the three names removed it fails with *"an element
  the UA stylesheet never paints is not laid out"*. Both directions were watched.
- Suite **67/67 twice** (133.85 s, 133.01 s), from a full clean build — `tools/check-build.py` reported all 68
  binaries current before the first run.
- Page **42373/49152 = 86.2%, unchanged**, re-measured with `tools/reference-render.sh` on the reference page
  (wikipedia `Web_browser`, 1024x768, sampled every 4px). The page contains none of `param`, `rp`, `noframes` or
  `template`, so there was nothing to measure.

## Scope

Compatibility work with no page effect, the same standing as rows 0.18, 0.24, 0.27 and 0.28. Landed because the
behaviour is specified and upstream, not because it moves a number.

Docs updated in the same commit: `CHECKLIST` row 0.29 ticked, `HANDOVER` §7w, the session-handoff table, and the
`COVERAGE` UA never-painted row.
