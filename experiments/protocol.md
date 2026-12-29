# Factory comparison — draft protocol, not preregistered

Question: Under equivalent task conditions, does an evidence-directed harness reduce total cost of accepted problem outcomes while maintaining assurance and later changeability?

Arms: conventional human workflow; same agent/model/tools with ordinary prompt-and-review; evidence-directed harness. For isolating harness effect, the two agent arms are primary. Human comparison is exploratory unless expertise, access and resources can be made comparable.

Unit: isolated task plus a follow-up maintenance task, stratified by routine/novel, useful/unnecessary, outcome observability, risk. Randomize assignment within strata with a recorded seed. If tasks repeated across arms, use isolated clean environments; no sharing of solutions or holdout criteria. Select sample size after pilot variance estimates, not from desired result. Pilot tasks excluded from confirmatory evaluation.

Primary outcomes: accepted independently checked problem outcomes and total resource expenditure, reported separately. Include rejected runs, retries, exploration, reviewer effort, API charges, infrastructure and amortization scenarios. Never hide failed tasks in cost-per-success denominator. Compare matched acceptance thresholds, not commit counts. Specify risk budget before experiment. Secondary: defects by class, unnecessary interventions, change-task success and cost, missed material escalations, unnecessary escalations, user burden.

Independent adjudication: freeze objective and acceptance criteria before implementation; separate source of oracle from producer; blind reviewer to arm where feasible; document disagreements and ambiguous labels. No-change decisions receive independent checks; include tasks where action is essential. Do not redefine criteria after seeing outcomes. Reserve held-out tasks for harness revision. Keep model versions, time windows, tool permissions and budgets recorded.

Threats: shared model errors, contamination, differences in expertise, unequal task difficulty, incomplete real-world oracle, stochastic costs, learning across repeated tasks, and distribution shift. Report uncertainty and individual task outcomes, not just averages. No use of sensitive production data without appropriate consent and controls.

Stopping rule: stop for risk-budget violation, exhausted resources or predeclared evidence threshold, not a preferred outcome. Negative/null outcomes are publishable. No completed comparative data as of this draft.
