# Proposition-centered inquiry harness (fork of v0.19)

The original harness remains available unchanged in `harness/book.py`. This layer adds a proposition-level record, persistent adversarial roles, evidence and disposition contracts, integration checks, and a retrospective. It is not an independent peer reviewer. It does not autonomously edit the book or authorize philosophical commitments.

## Cycle
1. Select a proposition and snapshot the current graph, relevant manuscript files and ratified decisions. Specify the decision affected, strongest overlapping predecessor and possible defeat before writing. Keep a narrow scope.
2. Produce an attack packet for each selected lens. Attackers see the frozen original packet, not other attacks or the writer's defense. Persist objections; do not force consensus. For central cross-cutting claims use at least three lenses; for bounded claims at least two.
3. Research: record exact source and access scope or the missing evidence; no upgrade from inherited ledger. Specify empirical comparisons separately from philosophical arguments.
4. Defense: for every objection choose `defend`, `limit`, `reformulate`, `abandon`, or `defer`. A deferred material objection blocks semantic acceptance. A refutation must not be disposed of by style edits. State what changes in actual decisions, and what does not. Normative changes require author alignment under the existing policy.
5. Integration: manually apply only warranted changes; review transitive dependents, rerun inherited checks and relevant fixtures. Record actual changed paths and hashes. If no warranted change, record `no_change`; it is a successful inquiry outcome but not evidence of originality. New claims remain drafts. An independent reviewer and author still decide release.
6. Retrospective: evaluate defect resolution, remaining blockers, change size, real costs if measured, and possible regressions. No claim of improved philosophical quality from counts alone. Test harness changes against a fixed development set and separately specified challenge cases; local fixtures are not field trials.

## Commands
```
python harness/inquiry.py packet P10
python harness/inquiry.py propose P10 --roles pragmatist empiricist --runner 'your-model-adapter'
python harness/inquiry.py check
python harness/inquiry.py retrospective
python -m unittest discover -s inquiry -p 'test_*.py'
```
`propose` also accepts `--role-runner role=COMMAND` repeatedly to select separate backends (and `--runner` as fallback). All commands are argv parsed, no shell. External runner results are untrusted proposals and are saved to `runs/`; no automatic application. Separate invocations or different prompts do not establish independent models. Manual role passes in the current chat are recorded as same-model internal assessments. The JSON cycle records are committed only after integration. `check` checks record structure, provenance links, dependency coverage and current integrity; it does not certify source truth, novelty, quality or actual independent review.

Role history is reconstructed from committed objection/disposition records across propositions; there is no hidden mutable memory. The runner is a local subprocess adapter, not a provisioned agent service. The supplied pilot used in-chat role reasoning rather than model-adapter execution. A stub only tests the adapter plumbing.

## Wittgensteinian lens
For demarcation, rule applicability, transfer of competence and evaluator revision, include `wittgensteinian` in the selected roles where germane. Compare actual uses and a contrast case; distinguish stipulated technical criteria, empirical correspondence and ordinary-language description. A criticism of essence is not permission to reverse a ratified commitment. A finite fixture can expose ambiguity under specified interpretations, not resolve rule-following generally.

## Plural lenses and cross-attack (v0.22)
Select the smallest relevant subset of the 14 profiles. Initial attacks still receive the frozen packet separately. `propose P05 --roles luhmannian foucauldian marxist --cross --runner COMMAND` adds a second, explicit peer-attack pass: each role sees the other initial attacks, not their subsequent replies. The defender receives both rounds. Do not force reconciliation. The recorded pilot uses manual same-model lens passes, not independent external agents. For cycles 051 onward record `cross_attacks` (who challenges whom, concrete disagreement, disposition) and `progress` (previous inference, new consequence, rival, evidence class, blocker). The Lakatos-inspired assessment is not a mechanical quality score: philosophical clarification and empirical corroboration must be assessed separately. A defensive repair may be necessary but does not count as new empirical content. Do not require a philosophical or normative thesis to make an empirical prediction merely to pass this gate.

## Jurisdiction and professional independence (v0.23)
Select `abbottian` and `freidsonian` for claims about role replacement, competence and control. Distinguish task performance, actual decision rights, effective independent contestation and accountable responsibility. A jurisdictional history does not entail a normative judgment; do not infer professional decline from one credential or infer autonomy from formal approval.

## Epistemic independence under material dependence (v0.24)
Use `longinoian` and `hirschmanian` for capture and effective criticism. Separate funding, observation, durable reporting and disposition; test common administrative dependencies and a countercase where dependence does not cause capture. The ability to record a challenge is not evidence of uptake. A route must be authorized and need not grant the critic a veto. Record any unresolved objection without converting it into agreement.

## Inquiry termination and methodological counterframes (v0.25)
Use `peircean`, `kuhnian` and `feyerabendian` selectively to investigate premature closure, the admissible search space and the method itself. Distinguish a warrant that settles a material question from a justified termination due to cost, unavailable evidence or authority. Specify what observation could change the decision; do not generate endless doubt as activity.

A bounded counterframe is optional, not a new universal gate. Example (requires a locally configured, trusted model adapter):
```
python harness/inquiry.py propose P12 --roles kuhnian lakatosian --cross --counterframe feyerabendian --scope 'Investigate one excluded candidate family for the same problem' --counterframe-timeout 120 --runner COMMAND
```
The counterframe receives the original packet and declared scope, not the initial attacks. Its output is stored separately and passed to the defender as untrusted material. The scope is a prompt boundary, not an OS sandbox; the timeout bounds subprocess waiting, not tokens, external spend or descendants. No automatic integration, deployment, gate modification or authorial override is added. A genuine alternative must identify a discriminating argument or observation, lost capabilities, cost and stopping grounds. Keep the original acceptance obligations; if the obligations themselves need revision, propose a versioned change with proper authorization, not a bypass. Select counterframes only when a material question warrants their expense. The finite hypothesis-space fixture illustrates a scope/budget tradeoff, not model effectiveness or actual costs.

## Rival-relative comparison (v0.26)
For the current originality-directed series, records from cycle 065 onward include a counterframe with the strongest rival, its actual commitments, the incumbent's possible advantage, a discriminator, verdict and stopping condition. This is a record requirement, not a demand for an extra external invocation on every task. Treat equivalent and superior rivals as admissible outcomes. Where the comparison concerns practical utility, a composite mature baseline must receive equal capabilities, resources, evidence and authority; never equate existing practice with artifact-only delivery. Distinguish theoretical priority, explanatory economy, normative justification and empirical effectiveness. See `experiments/rival_comparison_protocol.md`. A negative comparison can justify removing a priority claim rather than adding a safeguard. The checker validates record completeness only.

## Historical transformation and causal attribution (v0.27)
Use `hegelian`, `whiteheadian`, and `bhaskarian` selectively. For a historical claim, distinguish internal tension, functional continuity, and an evidenced causal mechanism. A trace should identify the earlier conditions, intervention, changed conditions, actual change in obligations/authority and a competing explanation. Compare adoption and non-adoption where coherent; disclose differences in objectives or workload. Do not infer occupational contraction from task-level productivity, identity from names, social legitimacy from efficiency, or inevitable historical development from a dialectical analogy. A finite model can refute an inference under its assumptions, not certify the proposed mechanism in history. No extra gate or mandatory runner call; the existing rival and evidence contracts remain binding.

## Documented historical comparisons (v0.28)

For empirical historical claims, distinguish the dated intervention, contemporaneous design intent, observed use, later documentary evidence, and outcomes. Record the prior arrangement, changed capacity, retained or transferred obligations, rival mechanism and access limits. A vendor launch announcement establishes an offered capability or claim, not its realized effects. A later allocation of responsibility cannot be retrojected into an earlier period. Do not compare effect sizes across different treatments or outcome variables as if they estimated one quantity. A negative case or earlier explicit formulation can defeat a priority claim. See `inquiry/retrospective-071-074.md`. This is an optional investigation protocol, not an extra automatic publication gate.
