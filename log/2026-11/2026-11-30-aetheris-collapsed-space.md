# Aetheris — a space between two inline elements was counted twice

**Date:** 2026-11-30 · **Repo:** `drsamonline/The_Browser` · **Commit:** `b939ad13` · **Row:** 0.27

## Defect

`layout_inline_children` had two mechanisms for the same collapsed space. Row 0.19 added `cursor_x +=
space_advance` because `TextLayout` drops a leading space — it only emits spaces between two words of its own
run. But a run that is **nothing but whitespace** already carries one space in its own rect, so the advance
counted it twice.

Two links separated by one space sat **7.4px** apart where a space at 14.14px is **3.7px**. The figure caption
read "Wikipedia  web page" and now reads "Wikipedia web page".

## Upstream, read first

`LineBuilder::append_start_edges_of_collapsed_whitespace` (`Rust/src/layout/line_builder.rs:759-770`)
advances a line by a collapsed whitespace's `margin + border + padding`, and only when they are non-zero. **A
collapsed space is never a box.** That is the rule this engine was breaking in two directions at once.

## Fix

The advance is skipped for a whitespace-only run — the one case the rect already covers — and kept for runs
like `" displaying the"` whose leading space `TextLayout` drops.

## Evidence

- Fixture: the position of "beta" in `<a>alpha</a> <a>beta</a>` compared against the same two words inside
  one run, so no font metric is hardcoded. Fails on the old code with *"a space between two inline elements
  advances by one space, not two"*, passes on the new.
- Suite **67/67 twice** (149.51 s, 149.87 s).
- Page **42385 → 42373** and no band moved by more than **0.3 points**.

## Scope

A correctness fix with no measurable page effect, landed as one. The page's caption still breaks one word
earlier than the reference, which is row 0.22's documented font-width residual and not a defect.

## Method note

A spacing test must not hardcode a space width. Comparing a word's position against the same word in one run
makes the assertion font-independent, and it is the difference between a test that survives a font change and
one that has to be rewritten.

---

## Also today — the `sans-serif` face question, answered by measurement

Row 0.22 left open whether to prefer **Liberation Sans** over Noto Sans for `sans-serif`. Chromium's
`sans-serif` on this machine resolves to Liberation (385px for the test string against Noto's 405px), so
matching it would close the 20px gap that has been the residual on every line-breaking comparison since.

**Tried it: preferring Liberation gives 41544/49152 = 84.5% against Noto's 42373/49152 = 86.2% — 1.7 points
worse, 829 pixels.** The page's text does not follow chromium's `sans-serif` choice even where the string
metric agrees. The experiment was reverted and the candidate order left as it is.

The value here is not the answer but its shape: a decision that had been argued twice from principle is now a
number, and the argument for Liberation — which is sound on its own terms — would have cost 829 pixels.
Recorded on row 0.22 and in `HANDOVER` 7t so it does not get reopened without the measurement.
