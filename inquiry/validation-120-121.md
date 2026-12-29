# Validation — v0.48-research / cycles 120–121

- Baseline: e170034; branch research-reconstructible-architecture; integration commit b05953a.
- G1 structural checks PASS (13 chapters, 13 propositions, 175 sources, no pending alignment).
- Inquiry record integrity PASS (79 records). Consequence overlay PASS (12 records).
- Unit tests PASS: 27 experiment tests (9 newly added), 29 inquiry tests, 7 consequence tests; 63 total.
- All four structural corruption regressions rejected as expected.
- Scripted exposed-case apparatus check: three blocks, nine completed arm sequences, eighteen successful recovery attempts; not a live comparison. Separate CLI smoke test with a scripted subprocess: three completed sequences and six successful recovery attempts, all on the exposed case. No actual provider called.
- `git diff --exit-code e170034 -- alignment constitution` PASS; all eight authorial decisions unchanged. `git fsck --full` PASS before release validation commit. `git diff --check` PASS.
- PDF rendered with inherited Pandoc/XeLaTeX release script: 136 pages. Sampled affected pages 36–37, 97–98, 115–116 visually inspected for layout and legibility. No exhaustive visual or semantic reread.
- The pure-function evaluator does not execute generated source. Trusted subprocess adapters are not isolated sandboxes; no independent case author, reviewer, model worker, actual usage/cost, real provider outage, deployment recovery, or lifecycle comparison. No claim of statistical, semantic or publication certification; G2–G8 remain open.
