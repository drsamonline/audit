# 2027-01-02 — The two new kits brought to the house standard

`egui-kit` and `winstate` were created today with a crate, tests, README and CI. They had none of
the presentation surfaces the 41 repos carry, so this pass added them — the first real use of
`tools/landing_kit.py`.

| Surface | egui-kit | winstate |
|---|---|---|
| `docs/index.html` (own design) | yes — purple, "One theme, twenty-nine apps" | yes — teal, "One state file, written the same way" |
| Six local badges + favicon + portrait + UPI QR | yes | yes |
| `assets/readme/card.svg` + README visual block | yes | yes |
| README: Page link, Tests line, support block | yes | yes |
| `ASSETS.json` | 10 entries | 10 entries |
| `GATE.json` + claims runner (`cargo test` summed) | yes | yes |
| CI claims step | yes | yes |

`tools/verify.py`: 52 checks · 0 failed on both. gate-kit: links, meta, assets ok. CI green on
the Windows and ubuntu jobs with the claims step.

The landing kit ran unchanged: `python3 tools/landing_kit.py <repo> <config.json>`.
