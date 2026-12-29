# Cycle 106 — Editorial architecture | v0.39-research

Baseline `1991b23` (v0.38), branch `research-editorial-restructure`. Author request: organic chapter balance, remove surplus material, separate experiments from the exposition. This is one editorial integration cycle, not a new independent philosophical investigation. Four existing adversarial profiles were used as manual same-model lenses; no external runner or new source research.

## Allocation

- Keep chapters 1–8 in sequence: their roles are distinct. Combining the two short chapters simply to match lengths would hide the distinction between the object and revisability of ends, or between warranted architecture and the economics of inquiry. Move computational detail from 4–6 and 8 to Appendix A while retaining the necessary logical result.
- Chapter 9 retains the Marxian distinction between labor-saving capacity and its appropriation, commercial history, access and commons; numerical access and distribution tables move to A.7–A.8. The distinction is not based on technologically neutral production.
- Replace the standalone factory chapter with **The organization of productive power** (10) in Part IV. Preserve the historical factory, craft objection, production closure and mature decision-analysis precedent. Move jurisdiction, conception, Taylorism, effective criticism, exit and access from 11 here. Delete redundant explications where already supported in the new chapter; retain previous versions in Git. Factory design and comparison protocols move to Appendix B.
- Chapter 11 now moves from competence and its epistemic conditions to moral standing, Nietzschean perspectivism, precaution and refusal. No inference from technical ability to moral standing, and no newly settled ethical question. Preserve the unresolved refusal case.
- Chapter 12 concerns reflexive inquiry, revisability, effective criticism, observation, control and legitimate authority. Historical adverse cases (including Knight Capital and the retirement of an evaluation instrument) remain in the argument. Industrializing inquiry, specifications and comparisons belong in B. Details of constructed results and SQLite go in A, but the shared-oracle limitation, errors with incomplete dependencies or absent source audit, identical mature comparator, missing total-cost measurement and missing field comparison remain in the main text. None is represented as a new result.
- Keep chapter 13 as a short philosophical reconstruction rather than enlarge it to match chapter lengths. Preface and conclusion updated to reflect the new reading order and appendices.

## Result and limits

| Words (whitespace-delimited; headings included) | v0.38 | v0.39 |
|---|---:|---:|
| Preface + 13 chapters | 44,354 | 38,407 |
| Chapter 9 | 4,263 | 3,683 |
| Chapter 10 | 3,544 | 3,304 |
| Chapter 11 | 7,153 | 4,346 |
| Chapter 12 | 6,330 | 4,502 |
| Appendices | 0 | 5,606 |
| Total excluding references | 44,354 | 44,013 |
| PDF pages including references | 126 | 126 |

Main argument is 13.41% shorter, full text excluding bibliography is 0.77% shorter. The bibliography still starts on page 112; the argument now ends before Appendix A begins on page 97, fifteen pages earlier. The longest chapter shrinks from 7,153 to 4,502 words. The new arrangement does not pretend that all chapters have equal argumentative weight. All 167 distinct numeric citation IDs previously used in the reader-facing manuscript remain in main text or appendices; all 169 bibliography entries remain. Eight authorial decisions, constitution, experiment code and result files are byte-identical. Earlier text is retrievable from the baseline commit; no need to duplicate it yet again in the notebook. The dependency graph retains proposition identities and dependencies for historical record compatibility; chapter 10 now also carries institutional material previously located in chapter 11. The existing harness is extended only to include and citation-check the appendices in the assembled book. The 13 chapter count is not sacrosanct; retaining it this pass avoids a purely quantitative merger.

The main residual weakness is reader comprehension of the central inference across the two ethical and institutional chapters. Independent reader testing, not another word-count target, should determine whether the remaining qualifications or examples are useful. The external empirical and semantic gates remain open. No claim that philosophical quality, novelty or the factory's effectiveness is certified by this reconstruction.
