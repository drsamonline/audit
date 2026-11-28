# Aetheris — a run that starts mid-line continues at the line box's edge

**Date:** 2026-11-29 · **Repo:** `drsamonline/The_Browser` · **Commit:** `7c1cff2c` · **Row:** 0.25

## Defect

`TextLayout::layout` wraps the lines of one text run and placed every line at the run's own `x`. That is
only correct when the run begins at the line's left edge. A run starting part-way along a line indented all
of its continuation lines to that x.

On the reference page a run starting at **473.8** put every line after it at 473.8 — the left half of the
column was empty — and the same mechanism put a comma at the start of a line once row 0.24 stopped an empty
span from forcing a break.

| | before | after |
| --- | --- | --- |
| `... As of 2026` / `,the most used browsers worldwide are Google Chrome ...` | the page | — |
| `... As of 2026, the most used browsers worldwide` / `are Google Chrome (~69% market share), Safari (~16%),` | — | the page |

## Fix

`layout()` takes `continuation_x`. Lines after the first start there and are measured against
`x + available_width - continuation_x`. `layout_inline_children` passes the block's left edge.

## Evidence — the score went down and the layout got better

| measure | before | after | reference |
| --- | --- | --- | --- |
| pixel agreement | 41897/49152 | **41845/49152** | — |
| ink, left y 600-704 | 1894 | **3402** | 4689 |
| ink, right y 600-704 | 778 | **768** | 710 |

52 pixels worse on the score, and the left half of that band more than doubles toward the reference. The
score falls because the text is now where it belongs, so every other defect in it shows. This project keeps
the ink instrument for exactly this, and this is the fifth time on this page that the two disagree.

The fixture fails on the old behaviour with *"every line after the first starts at the line box's left edge,
not the run's own x"* and passes on the new one. Suite **67/67 twice** (125.58 s, 125.32 s).

## Scope

This is the half of row 0.21 that earns its place on its own. Row 0.21's branch carried the same
`continuation_x` change inside a much larger rewrite of the line model — an explicit y per line, a band jump
and a pre-break — worth about a tenth of a point on the page. That branch stays parked; this is the piece
with a page-level justification.

Row 0.23's comma-at-line-start symptom is now gone on the page, fixed by rows 0.24 and 0.25 rather than by a
break-prohibition rule. It should be re-measured and closed with that explanation.

---

## Row 0.23 closed — `c2da9538`

Row 0.23 was opened for a line beginning with a comma. A paragraph-level scan of the whole page now finds **no
line in the visible region that begins with closing punctuation**: 100 blocks, 321 lines, and all 14 remaining
hits are below **y=8500** — outside the 768px viewport — each starting with `.` at x=75.2 and not investigated.

The two lines the row was opened for now read:

    ... As of 2026, the most used browsers worldwide
    ... As of 2023, an estimated 5.4 billion ...

**The mechanism was never a missing break-prohibition rule.** An empty `<span>` held the whole remaining line
(row 0.24), which forced a break; once that stopped, the run after it started mid-line and indented its
continuation lines to its own x (row 0.25). Two ordinary layout defects, each fixed with its own fixture, and
the punctuation symptom went with them.

Four candidate causes had been eliminated by measurement before that — the `else if` re-layout at
`layout.cpp:654-656`, a break-before-comma rule, the `display:none` element between the span and the comma, and
a span-plus-comma fixture that did not reproduce. The instrument that closed it was `AETHERIS_TRACE_INLINE=1`,
which was already in the engine.
