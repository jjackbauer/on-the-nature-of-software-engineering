# Consequence-driven inquiry (v1)

An overlay on the inherited proposition harness, not a replacement for it. Its task is to extract warranted consequences from the book's commitments and to identify which institutional or technical decisions they change. It does not maximize controversy, certainty, length or agreement.

1. Freeze the inherited proposition, the precise consequence, premises (with P-identifiers or source), and a concrete affected decision. Identify its strongest mature rival and what that rival already explains.
2. Before drafting, state a defeat condition and the evidence class. Seek counterexamples that defeat the inference rather than disagreements with its conclusion. Separate refutation (premises/inference fail), scope restriction (countercase qualifies the proposition), non-defeating resistance (discomfort, convention or contrary preference), and open evidence gap (empirical or normative question genuinely unresolved).
3. For every material objection, record disposition and reasons. Retain a warranted disruptive implication even if unpopular. Abandon an inference when defeated. Narrow only to address a concrete limitation. Defer unsupported claims, including empirical superiority. Record the discarded alternative; do not quietly replace the frozen claim with a weaker one and count it as a success.
4. For proposed representation changes, distinguish human legibility, arrangement-level maintainability, domain fidelity, recoverability, operational observability, and legitimate authority. Compare actual available successor arrangements under identical obligations; include provider loss and incident response. Agent agency is permission to propose, explore and criticize, not authority to revise external obligations or deploy unchecked changes.
5. Integrate the strongest warranted consequence into the primary argumentative location. Retain material qualifications; move repeated defensive exposition into the research record only when no argument is lost. Record where the consequence appears. Review all graph dependents. Run inherited gates and this overlay; retain no-change and rejected outcomes. Never certify semantic correctness by a structural test.

Commands (repo root):

```
python harness/consequence.py packet P11
python harness/consequence.py check
python consequence/test_consequence.py
```

`packet` emits the inherited context and the consequence protocol for a research agent. `check` validates cycle records, evidence class, objection/disposition pairing, integration anchors and provenance; it cannot judge the truth of reasoning. No external model runner is required or claimed. Existing `harness/inquiry.py` remains available for actual configured runner calls. Independent criticism, source verification and author approval remain release blockers.
