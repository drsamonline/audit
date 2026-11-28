# Aetheris — an empty inline box takes no width

**Date:** 2026-11-28 · **Repo:** `drsamonline/The_Browser` · **Commit:** `a4c450af` · **Row:** 0.24

## Defect

An inline box with no content kept the whole remaining line. Shrink-to-fit measured the children against
the available width and then took `fitted = extent - content.x`, but the guard read
`if (fitted > 0 && fitted < content_width)`. `fitted` is already clamped at zero, so the extra `> 0` did
nothing for a normal box and everything for an empty one.

`aaa<span></span>bbb` in a 300px container rendered on two lines: the span measured `w274.3`, and the `bbb`
after it dropped to `y=16.8`. It now renders on one line with the span at `w0.0`.

## How it was found

Chasing row 0.23 — a line beginning with a comma. The engine's own `AETHERIS_TRACE_INLINE` trace showed an
element with `natural=726.0` at `cursor_x=473.8`, and a second trace on the measuring pass showed it was an
**empty span, `kids=0 h0.0`**, reporting the full available width. A minimal fixture confirmed it in isolation.

## Evidence

| | before | after |
| --- | --- | --- |
| empty span width | 274.3 | **0.0** |
| `bbb` position | y=16.8 (next line) | **y=0.0 (same line)** |
| page agreement | 41885/49152 | **41897/49152** |

- The fixture fails on the old guard with *"an empty inline box takes no width rather than the rest of the
  line"* and passes on the new one — watched both ways.
- Suite **67/67 twice** (136.31 s, 132.56 s).

## Scope

A correctness fix, not a page move: twelve pixels. Empty inline elements are common (icons, clearfixes,
`::before` hosts), so the defect was reachable widely even though this page barely noticed.

It does **not** close row 0.23. The page's empty span still measures 726.0 after the change, so it reaches
that width by another path, and row 0.23 stays open with four candidate fixes eliminated by measurement.

## Method note

Two things earned their keep: the trace facility already in the engine, and proving the fixture red with its
own fix disabled. The same session produced a fixture that failed for the wrong reason (it did not descend
into a `<span>`), which is why the red-check is not optional.
