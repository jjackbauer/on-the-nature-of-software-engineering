# On the Nature of Software Engineering — working repository
Author: [historical editorial byline]. English working manuscript. v0.59-research, editorial cycle 142 (December 2026).

Private repository. History, older drafts and research notes retain identifying information. Distribute only reviewed reader exports. See reviews/cycle-142.md and constitution/voice.md.

The purpose is a defensible philosophical book, not maximal chapter output. The repository is the persistent state. No service, API credentials, or remote repository is required for the local checks.

## Start here
- `AGENTS.md`: operating contract for a coding/writing agent.
- `constitution/`: author-derived working commitments and voice.
- `alignment/decisions/A-001.md`: author-ratified instrumental demarcation; A-002 resolved in cycle 015; A-003 resolved in cycle 018; A-004 resolved in cycle 021; A-005 resolved in cycle 024; A-006 resolved in cycle 027; A-007 resolved in cycle 030. No pending alignment at the v0.17 checkpoint.
- `reviews/cycle-009.md` and `reviews/cycle-010.md`: global internal review, synthesis and release blockers; earlier cycles preserved.
- `manuscript/`: chapters and reference list; `arguments/graph.json` maps claims to dependencies and sources.
- `research/evidence.json`: evidence ledger; metadata/abstract checks do not count as full-text verification.

Run from the repo root (Python 3.10+, no dependencies):
```
python harness/book.py status
python harness/book.py check
python harness/regression.py
python experiments/cost_fixture.py
python experiments/oracle_fixture.py
python harness/book.py build
python harness/book.py packet 01
```
Build produces the reader-facing `build/manuscript.md`. The research notebook stays separate at `manuscript/research-notebook.md`. Optional `python harness/book.py pdf` uses pandoc and XeLaTeX. A model runner can be used with `python harness/book.py cycle 01 --runner 'your-stdin-to-stdout-command'`; it emits reviewable proposals in `runs/`, never silently writes manuscript or constitution. The runner must return plain text; the harness calls it four times with different role prompts. It does not claim model independence if the same backend is used. See `harness/workflow.md`.

Cycle completion means reviewable evidence, not publication readiness. All inherited chapters remain drafts. Authorial alignment decisions must be recorded and propagated before affected chapters can be released. No autonomous service has been deployed. The original private archive included Git history. That history is not part of this publication candidate.

Cycle 011 adds selected primary-text review and an executed synthetic oracle demonstration. See `reviews/cycle-011.md` and `experiments/oracle_protocol.md`; no comparative factory trial has yet been run.

Cycles 012–014: knowledge recoverability (executed synthetic fixture), historical boundary case, and multidimensional resource economics. Run `python experiments/recovery_fixture.py`. A-002 was pending at that historical checkpoint; now resolved. See `alignment/decisions/A-002.md` and the three review files. No independent reviewer or comparative experiment.

Cycles 015–017 resolve A-002, extend comparative institutional economics and execute `python experiments/distribution_fixture.py`. A-003 asks how to evaluate conflicts between aggregate gains and distribution; no unauthorized rule adopted. See `alignment/pending/A-003.md`. All structural gates checked; no independent review or empirical comparative experiment.

The v0.10 PDF uses the smaller book-like trim and a contents page; reproduce with `bash harness/render_release.sh` (Pandoc, XeLaTeX, DejaVu fonts). Page counts are not directly comparable with v0.9.

Cycles 018–020 resolve A-003 as D qualifying C, develop post-anthropocentric engineering without technological salvation, and distinguish functional competence from moral standing. A-004 asks whether the book should adopt an independent nonhuman axiology or retain a narrower engineering scope. See `alignment/decisions/A-003.md` and `alignment/pending/A-004.md`. Seven sources added at limited access scope. Internal editorial review only; no new empirical study. The historical note above about A-003 is superseded.

Cycles 021–023 ratify A-004, extend the moral inquiry beyond technical competence, and identify the unresolved decision about precaution under credible uncertainty (A-005). Six new sources, with mixed access scopes. See the decision record, pending question and review notes. No claim about consciousness or rights of current software; no new empirical study. The historical A-004 note above is superseded.

Cycles 024–026 resolve A-005 with the author’s Nietzschean qualification, review selected primary passages and distinguish motive attribution from causal risk and regulatory authority. The finite quota fixture can be reproduced with `python experiments/control_fixture.py`; it is a constructed example, not comparative evidence. A-006 asks a conditional question about the moral significance of a refusal of nonessential service, not unrestricted operational power. Independent review and comprehensive verification remain outstanding.

Cycles 027–029: A-006 ratified as philosophical openness; the book adopts no general theory of artificial autonomy or designer entitlement. Version-bound warrant fixture demonstrates stale approval on a finite, constructed trace space: `python experiments/warrant_fixture.py`. A-007 asks whether engineering requires an objective established at arrangement level or can emerge from organized adaptation alone. Source ledger records selected passages and an excerpt-level reading lead. No independent review, actual factory comparison, or publication acceptance.

Cycles 030–032: A-007 ratifies objective-accountable engineering. The Dewey and Ashby passages were examined; Lehman was checked through the indexed abstract. The observation fixture enumerates all 15 partitions and 1,555 deterministic policies: `python experiments/observability_fixture.py`. No independent review, comparative factory trial or publication approval. See the three cycle reports.

Cycles 033–035: selected passage/abstract checks for six inherited sources, canonicalization of duplicate reference 42 to 11, targeted objective-accountability coherence pass and integrated hypothetical payment-service example. The research notebook and historical bibliography notes remain in the repository, outside the reader-facing manuscript. Reran seven existing finite fixtures and four structural regression checks. No new comparative empirical evidence, independent review or author decision. See the three cycle reports.

Cycles 036–038: initial access-level triage of all 15 remaining inherited references (not full-text verification); graph-level adversarial audit, stronger goal-displacement diagnostic, and restructuring of Chapters 11–12. No new philosophical commitments. See the three review reports.

Cycle 039: author-directed editorial hardening of all 13 chapter conclusions and the preface; G7 and reviewer contract now require decisive warranted conclusions rather than conciliatory closure. All seven prior authorial decisions preserved. No new evidence or independent review. See `reviews/cycle-039.md`.

Cycles 040–042: explicit confrontation with Feenberg, Argyris and Wieringa; production-closure diagnostic, Knight Capital regulatory case, demarcation clarification and relevance-directed review requirement. Four source entries added at mixed access levels. Internal review only; no new real-world factory trial, no certified originality or publication approval. See `reviews/cycle-040.md`–`cycle-042.md`.

## Research fork
See `inquiry/README.md` and `harness/inquiry.py` for proposition-centered adversarial research. This branch preserves the original v0.19 commit and all ratified decisions. Run `python harness/inquiry.py check` in addition to inherited checks.

Research fork checkpoint v0.20-research: cycles 043–046; three targeted chapter changes and one deliberately unchanged synthesis. See `inquiry/retrospective.md`. The version is a working experiment, not a replacement release or certified improvement over v0.19.

Research fork checkpoint v0.21-research: cycles 047–050 add a persistent later-Wittgenstein lens; distinguish analytic demarcation from ordinary word use, formal rule execution from domain interpretation, and competence from mere conformity. A fourth cycle deliberately leaves the evaluator argument unchanged. New finite rule-interpretation fixture is executable. See `inquiry/retrospective-047-050.md`. No external runner, independent peer or new empirical comparative trial. A-001 through A-007 are unchanged.

Research fork checkpoint v0.22-research: cycles 051–055 add Luhmann, Simondon, Foucault, Lakatos, Polanyi and Brandom as selective lenses (14 total). New optional `--cross` proposal pass; records from 051 onward carry cross-attack and rival-relative progress fields. Four targeted chapters revised; one deliberately unchanged. Two finite fixtures and one proposed transfer comparison, not independent empirical corroboration. See `inquiry/retrospective-051-055.md`. No new authorial commitments, external model run or publication approval. The original v0.21 checkpoint remains intact.

Research fork checkpoint v0.23-research: cycles 056–058 add Abbott and Freidson lenses (16 total), distinguish capability, jurisdiction and accountability, and test the difference between recommendation accuracy and effective independent contestation. A documented NCEES credential decision is a limited historical boundary case; the jurisdiction fixture is a constructed truth table, not empirical validation. The synthesis was deliberately left unchanged. See `inquiry/retrospective-056-058.md`. No new authorial commitments, external model run or publication approval.

Research fork checkpoint v0.24-research: cycles 059–061 add Longino and Hirschman (18 total), distinguish material dependence from captured judgment, and examine common administrative dependencies of criticism. The FAA announcement documents allegations and reports fulfilled certification duties; not proof of failed certification. A finite dependency model evaluates four arrangements and all subsets of three blocked domains. No ownership doctrine adopted, no independent model or empirical trial. See `inquiry/retrospective-059-061.md`.

Research fork checkpoint v0.25-research: cycles 062–064 add Peirce, Kuhn and Feyerabend (21 lenses). Separate warranted resolution from termination and candidate generation from adjudication. Optional `--counterframe` proposal invocation with explicit scope and subprocess timeout; smoke-tested using a deterministic adapter, not an external model. The new finite hypothesis-space fixture compares two proposal families at four query budgets across eight targets; neither family solves out-of-scope targets. No mandatory pluralism or new authorial commitments. See `inquiry/retrospective-062-064.md`. No independent review, field trial or established novelty.

Research fork checkpoint v0.26-research: cycles 065–067 test the book against mature decision analysis, independent assurance and a composite rival. Priority claims for inaction and independent verification are explicitly rejected. Four constructed decision comparisons yield no distinctive verdict; prospective matched study specified, not executed. The rival record contract is checked structurally. No new synthetic fixture was created merely to certify the synthesis. See `inquiry/retrospective-065-067.md`.

Research fork v0.27-research: cycles 068–070 add Hegelian, Whiteheadian and Bhaskarian lenses, distinguish endogenous changes in the conditions of engineering from exogenous change, and test continuity across institutional succession. Run `python experiments/endogenous_conditions_fixture.py`. See `inquiry/retrospective-068-070.md`. The new historical claim is conditional, not a prediction of occupational decline or a certified novel theory of history.

Research fork v0.28-research: cycles 071–074 compare FORTRAN, cloud/SRE, CI, and contemporary AI assistance/agent evaluation using documented sources. See `inquiry/retrospective-071-074.md` and `research/source-notes/cycle-071.md` through `cycle-074.md`. These are bounded historical case analyses, not a longitudinal causal study. No new fixture or runner is claimed.

Research fork v0.29-research: cycles 075–077 examine the construction of professional identity, the contractual form of software, and the allocation of conception and execution. See `inquiry/retrospective-075-077.md` and `research/source-notes/cycle-075.md` through `cycle-077.md`. The selected histories support distinctions, not a population-level causal or novelty claim. No new mandatory gate, persona or synthetic experiment was necessary.

Research fork v0.30-research: cycles 078–080 examine historical software factories, component reuse, 4GL, CASE and model-driven engineering. See `inquiry/retrospective-078-080.md` and source notes. Compare repeatable production and novel-problem inquiry without treating historical limits as permanent or earlier abstractions as failures.

Research fork v0.31-research: cycles 081–083 examine Smith, Babbage, Schumpeter, Ruskin, Morris, the Software Craftsmanship Manifesto and Taylor. Distinguish artifact quality, capability reproduction and the value of activity itself; compare effective contestation and method revision rather than mechanization alone. See `inquiry/retrospective-081-083.md`. No new persistent role, experiment or independent validation is claimed.

Research fork v0.32-research: cycles 084–086 integrate the author's clarification about automation and the mode of production. Separate labor-saving capability, appropriation of time and income, and practical agency; use Marx, Arendt, Gorz, Illich, Marcuse and the Kellogg working-time case with explicit access limits. See `inquiry/retrospective-084-086.md`. No new ownership doctrine, persistent role, experiment or independent validation is claimed.

Research fork v0.33-research: cycles 087–089 apply A-008 to Marx's general intellect, physical and institutional scarcity, and the conditions of effective use. See `inquiry/retrospective-087-089.md` and `experiments/access_protocol.md`. The access fixture is synthetic; no claim of empirical superiority, comprehensive theory of value, or new ownership doctrine.

Research fork v0.34-research: cycles 090–092 investigate the reproduction of commons-based productive capacity, actual forkability, and the integration and governance of peer-produced knowledge. See `inquiry/retrospective-090-092.md` and source notes. No new normative commitment, persistent lens or synthetic fixture; no independent comparative validation. PDF rendering now wraps bare bibliography URLs.

Research fork v0.35-research: cycles 093–095 compare situated knowledge transfer, Basili's Experience Factory, local applicability, shared-origin errors and independent inquiry. See `inquiry/retrospective-093-095.md`, `experiments/learning_reuse_protocol.md` and the executed finite fixture. No new permanent role, independent review, or comparative empirical evidence.

Research fork v0.36-research: cycles 096–097 execute a controlled SQLite transfer-policy benchmark. See `experiments/sqlite_transfer_benchmark_protocol.md`, `experiments/sqlite_transfer_benchmark.py` and `inquiry/retrospective-096-097.md`. A matched mature selective comparator is intentionally operationally identical to the book-inspired rule; no claim of incremental superiority. Independent field protocol remains outstanding.

Research fork v0.37-research: cycles 098–100 reconstruct the philosophical spine, condense Chapters 11–13 and preserve displaced material in `manuscript/research-notebook.md`. A-008 is explicit in the preface. The 169 references and eight authorial decisions are retained. Negative benchmark evidence remains in the reader-facing manuscript. No new empirical or originality claim; see `inquiry/retrospective-098-100.md`.

Research fork v0.38-research: cycles 101–105 reconstruct the argument and test its indispensability, immanent coherence and intellectual identity. Reorder Chapters 9, 11 and 12 around their philosophical functions; archive the earlier text without erasing negative evidence. Preserve the eight decisions and all reference entries. See `inquiry/retrospective-101-105.md` and `inquiry/validation-101-105.md`. Same-model manual reviews, no independent validation or new experiment.

Research fork v0.39-research: cycle 106 restructures the main text, places the organization of productive power in Part IV, separates competence and moral standing from institutional organization, and moves detailed experimental material and optional factory design to two reader-facing appendices. The existing build and citation check include `manuscript/appendices.md`. See `inquiry/retrospective-106.md`. No new empirical result or independent review; authorial decisions unchanged.

Research fork v0.40-research: cycle 107 assigns primary argument locations and ablates repeated defenses, preserving empirical limits and appendices. See `inquiry/retrospective-107.md`. Same-model review, no independent reader test.

Research fork v0.41-research: cycle 108 repairs conceptual transitions and the conclusion of Chapter 11, returns to the opening hypothetical in Chapter 13, and retains the six-part architecture. See `inquiry/retrospective-108.md`. Targeted same-model review only; independent reader comprehension remains untested.

Research fork v0.42-research: cycle 109 integrates structural discovery, the economics of deliberation and delegated method invention. See inquiry/retrospective-109.md and research/source-notes/cycle-109.md. No new authorial decision, independent model review or comparative experiment.

Research fork v0.43-research: cycle 110 adds a consequence-directed overlay and investigates maintainer-relative maintainability, representational agency and the Langlands analogy. Run `python harness/consequence.py check` and `python consequence/test_consequence.py` alongside inherited checks. No external reviewer or empirical comparative study. See `inquiry/retrospective-110.md`.

Research fork v0.44-research: cycles 111–113 develop representation-sensitive domain knowledge, interpreter-independent recovery, and the economics of representational agency. Run `python experiments/domain_distinction_fixture.py` for the bounded 100-history fixture. Mature event retention matches the detailed representation; no actual agent comparison or provider-loss trial is claimed. See `inquiry/retrospective-111-113.md`.

Research fork v0.45-research: cycles 114–116 investigate machine-addressable domain inquiry, the difference between interpreter agreement and domain warrant, and a candidate architecture for nonhuman maintenance. Run `python experiments/machine_addressable_fixture.py` and `python experiments/test_machine_addressable.py`. Two interpreters and mature centralized conventional code match on all stipulated policy cases and counterfactual queries; all agree on equivalent corrupted policies. A separately written stipulated oracle detects errors. No actual human/agent comparison or provider outage; see `inquiry/retrospective-114-116.md` and Appendix B.3.

Research fork v0.46-research: cycles 117–118 implement a local cumulative-domain-inquiry factory and five sequential policy tasks. Run `python experiments/cumulative_factory.py --out /tmp/domain-replay` (fresh directory), and `python experiments/test_cumulative_factory.py`. The mature conventional retained-table baseline beats the unnormalized rule graph; narrowly normalizing Boolean operand order matches the baseline. Both bad policy and corrupted cache are rejected without changing accepted state. Optional trusted local adapters for flat and revisable model proposals are documented in `experiments/cumulative_factory_README.md`. Only scripted replay and mock adapter tests executed; no real model comparison, lifecycle cost or independent field evidence. See `inquiry/retrospective-117-118.md`.

Research fork v0.47-research: cycle 119 freezes a fresh three-task case and oracle, executes same-session model-authored flat/revisable proposals, and adds `experiments/worker_trial.py` and configurable `experiments/model_http_adapter.py`. Both pilot arms pass; artifact sizes and churn yield mixed results. See `experiments/worker_trial_protocol.md` and `inquiry/retrospective-119.md`. The pilot is not an isolated live study. The optional HTTP adapter requires explicit configuration and has not made live requests.

Research fork v0.48-research: cycles 120–121 implement the three-arm preregistered finite reconstruction study (`experiments/reconstruction_study.py`, `experiments/reconstruction_study_README.md`) and develop architectural continuity as continuity of justified capacity, rather than implementation identity. Scripted exposed-case regression only; no external model endpoint contacted or independent confirmatory experiment. See `inquiry/retrospective-120-121.md`.

Research fork v0.49-research: cycles 122–123 derive the economics of architectural retirement and distinguish cheap artifact production from control of viable substitution. Chapters 6, 8, 9, 10 and 13 and the preface revised. Stipulated lifecycle cost illustration only; no new empirical comparison or source verification. All eight decisions retained. See `inquiry/retrospective-122-123.md`.

Research fork v0.50-research: cycles 124–125 distinguish product delivery from reproduction of productive power; examine licensing, shared capacity, outsourcing and self-eliminating services. Chapters 9, 10, 12, 13 and preface revised. Constructed cost comparisons and prospective capacity test only; no live trials, procurement data or new source verification. See `inquiry/retrospective-124-125.md`.

Research fork v0.51-research: cycles 126–127 develop reflexive creative destruction and continuing revolution as permanent contestability of institutional forms. Selected primary passages from Schumpeter and Mao support the conceptual bridge; no historical inevitability or new empirical claim. Run `python harness/dialectic.py packet P12`, `python harness/dialectic.py check`, and `python dialectic/test_dialectic.py`. Inherited gates remain intact. The overlay itself is provisional; see `inquiry/retrospective-126-127.md`.

Research fork v0.52-research: cycles 128–129 reconstruct the six-part manuscript around instrumental ontology, historical materialism and reflexive dialectics. All chapter IDs and citation inventories are preserved. The preface is rewritten; the running merchant example connects the three movements; Chapter 12 is compressed and Chapter 13 reconstructs the argument around technical necessity, economic reproduction and successor dependency. Prior text preserved in the research notebook and Git. No new research claims of empirical superiority, sources, authorial decisions or gate changes. See `inquiry/retrospective-128-129.md` and `inquiry/validation-128-129.md`.

Research fork v0.53-research: phase 130–133 develops endogenous obsolescence, reproductive independence, reflexive supersession and production of intelligibility without altering A-001–A-008. `synthesis/` contains the successor proposal workflow, seven-perspective internal reviews and composite rival comparison. Run `python harness/synthesis.py check` alongside all inherited checks. The conceptual-agency protocol is prospective; see `experiments/conceptual_agency_README.md`. See `inquiry/retrospective-130-133.md` for limitations and stopping conditions.

Beyond v0.53: see `research/necessity/` for the dynamic theory, primary-source notes, mode-selective successor workflow, compression record and retrospective. No live comparative agent study or independent assessment was performed.

Research fork v0.55-research: inquiry 138 compares produced necessity, persistence, material exposure and actual obstruction, adding bounded historical evidence from Y2K and a deduction about obligations created through reliance. See `research/necessity/discrimination-v55.md` and `research/necessity/validation-v55.md`. No new mandatory research overlay or independent trial; full literary review and complete clean regression run remain outstanding.

Research fork v0.56-research: inquiry 139 distinguishes expansion of warranted ends from avoidable design-generated demand and relates production to consumption. See `research/necessity/productive-demand-v56.md`; no new comparative agent evidence or mandatory overlay.

Research fork v0.57-research: inquiry 140 connects the allocation of released productive capacity to the feasible field of subsequent inquiry. See `research/necessity/command-of-capacity-v57.md`. The budget counterexample is deductive; two NBER abstracts supply bounded contrasting workplace evidence, not a software-specific test. No additional mandatory harness, independent review or live model study.

Research fork v0.58-research, inquiry 141. Chapter 12 asks what the factory can correct. Appendix B.1 proposes paired migration probes. See research/necessity/inquiry-141.md and inquiry/validation-141.md.
