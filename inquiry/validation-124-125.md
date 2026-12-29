# Validation — v0.50-research / cycles 124–125

- Baseline d50cedf; branch research-reproduction-of-capacity; integration commit 809fdc5.
- G1 structural checks PASS: 13 chapters, 13 propositions, 175 sources, zero pending alignment.
- Inquiry checks PASS (83 records); consequence checks PASS (16 cycles).
- Unit tests PASS: 27 experiment, 29 inquiry, 7 consequence (63 total). Four deliberate structural corruptions rejected as expected.
- `git diff --exit-code d50cedf -- alignment constitution` PASS; all eight decisions unchanged. `git diff --check d50cedf` and `git fsck --full` PASS before release commit.
- Stipulated arithmetic independently checked with Python fractions: 120 vs 116; 110 vs 114; break-even 3/8; shared capacity 115 vs separate 150. These are constructed comparisons, not observations.
- Pandoc/XeLaTeX release build PASS (145 pages). Sampled pages 1, 65, 66, 76, 79, 106 and 109 rendered and visually inspected; no exhaustive visual or semantic review.
- A cycle-125 record-construction exception was repaired by restoring uncommitted edits and rerunning integration; inherited checks were not changed.
- Same-model manual adversarial review; no independent reviewer, new external source verification, live worker trials or measured market/lifecycle comparisons. G2–G8 remain uncertified.
