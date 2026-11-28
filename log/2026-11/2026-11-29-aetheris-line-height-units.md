# Aetheris — `line-height` with a unit was the bare number

**Date:** 2026-11-29 · **Repo:** `drsamonline/The_Browser` · **Commit:** `d46e2c09` · **Row:** 0.26

## Defect

`line_height()` read the number out of the value and returned it for **any** unit. A bare number was
correctly a multiplier of the font size; `em`, `rem`, `%` and `px` all fell through to `return parsed`.

A figure caption with `line-height: 1.4em` at `font-size: 88.4%` therefore got a **1.4px** line height against
a **14.14px** font. It rendered as eight lines of 1.4px stacked on top of each other instead of three lines of
19.8px — the worst band on the page, y 640-704, at **52.2%**.

## Fix

A bare number stays a multiplier; every other form goes through `css_length_px` with the font size as its
reference, so `em` and `%` resolve against the element's own size and `px` is absolute.

`rem` still resolves against the element's own font size rather than the root — the limitation
`css_length_px` documents for the whole engine, unchanged by this fix.

## Evidence

| measure | before | after |
| --- | --- | --- |
| pixel agreement | 41845/49152 = 85.1% | **42385/49152 = 86.2%** |
| band y 640-704 | 52.2% | **65.4%** |
| every other band | — | **unchanged** |

**+540 pixels, the largest single fix of the session.** The shape matters as much as the size: one band moved
by thirteen points and eleven others did not move at all, which means one thing was wrong rather than many.

The fixture over `1.4em`, bare `1.4`, `150%`, `20px` and `normal` fails on the old code with *"1.4em is 22.4px
at a 16px font, not 1.4px"* and passes on the new one. Suite **67/67 twice** (126.64 s, 125.66 s).

## How it was found

Not by guessing: the per-band table pointed at y 640-704, the crop showed the caption drawn twice and
overlapping, and a fragment dump showed `h=1.4` on every fragment with y advancing by 1.4 — a 1.4px line
height. A style dump then showed `line-height: 1.4em` resolving to `1.40` against `font-size: 14.14`.

## Left open

The caption shows a double space before "web", which is a space-handling artefact of its own and not
investigated.
