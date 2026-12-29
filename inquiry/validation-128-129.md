# Validation — v0.52-research / cycles 128–129

- Baseline 49f2933; branch `research-dialectical-reconstruction`; cycle integrations 202e8e2 and 689a92e.
- G1 structure PASS: 13 chapters, 13 propositions, 178 sources, zero pending alignment. Inquiry PASS (87 records), consequence PASS (20 cycles), dialectic PASS (4 cycles).
- 72 unit tests PASS: 29 inquiry, 7 consequence, 9 dialectic, 27 experiment. Four structural corruption cases rejected as expected. Checks and gate definitions unchanged; no regression result is a semantic validation.
- All historical consequence anchors remain present. All chapter citation inventories and all eight alignment decisions retained. `git diff --exit-code 49f2933 -- alignment constitution harness/book.py harness/inquiry.py harness/consequence.py harness/dialectic.py harness/gates.md`, `git diff --check 49f2933` and `git fsck --full` passed.
- Pandoc/XeLaTeX release build PASS (141 pages). Pages 1, 2, 4, 49, 81, 94, 95, 104, 105, 106 and 141 rendered and inspected in a contact sheet. No exhaustive visual inspection.
- No new source verification, independent adversarial review, reader study, live agent comparison or causal institutional study. The editorial compression is not proof of improved reader comprehension. G2–G8 remain uncertified.
