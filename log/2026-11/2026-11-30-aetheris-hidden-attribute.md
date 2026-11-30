# Aetheris — the `hidden` attribute is a UA rule, not a declaration

**Date:** 2026-11-30 · **Repo:** `drsamonline/The_Browser` · **Commit:** `3ced5413` · **Row:** 0.28

## Defect

`hidden` never reached the cascade, because it is an **attribute** rather than a declaration, so the UA rules in
`display_for` could not see it. `aaa<span hidden>HIDDEN</span>bbb` rendered the hidden text.

Found while ruling out `display:none` as the cause of row 0.23 — a check that paid for itself twice.

## Upstream, read first

`Libraries/LibWeb/CSS/Default.css:324-326`:

```css
[hidden]:not([hidden=until-found i]) {
    display: none;
}
```

with `embed[hidden]` as the one exception (it stays `inline` at zero size). The check now sits beside the other
UA rules in `display_for`, which is where attribute-driven rules belong.

## Deviation, recorded rather than hidden

`until-found` is `content-visibility: hidden` upstream. This engine has no `content-visibility`, so
`until-found` is treated as hidden too. A box that must not paint is closer to `none` than to visible, but it
is a deviation and it is written down as one.

## Evidence

- Fixture: `<span hidden>HIDDEN</span>`, plus a second with `hidden=''`. Fails on the old code with *"an element
  with the hidden attribute is not laid out"*, passes on the new.
- Suite **67/67 twice** (132.27 s, 148.80 s).
- Page **42373/49152, unchanged** — and the reference page carries no `hidden` attribute at all.

## Scope

Compatibility work with nothing to measure, the same standing as rows 0.18, 0.24 and 0.27. Landed because the
behaviour is specified and upstream, not because it moves a number.
