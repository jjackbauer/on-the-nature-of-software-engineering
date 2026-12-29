# Controlled comparison instead of further theoretical expansion — cycles 096–097 / v0.36-research

Baseline v0.35, commit c1280ee. Branch research-benchmark. The original source snapshot was committed as e8f9425 before the constructed challenge suite. All eight authorial decisions unchanged.

## Results

The same SQLite 3.46.1 engine executed real SQL operations on twenty constructed target databases, four claims per database. Alternative SQL and row-count observations served as the oracle. No independent case selection, human adjudicator or model comparison. See `experiments/sqlite_transfer_benchmark_protocol.md` for policy specifications, limitations, and reproduction.

| Scenario | Fresh inquiry | Whole package | Mature selective | Explicit provenance |
|---|---:|---:|---:|---:|
| Correct source, incomplete context | 80/0 | 80/1 | 48/4 | 48/4 |
| Correct source, expanded context | 80/0 | 84/0 | 52/0 | 52/0 |
| Corrupt source, no audit | 80/0 | 80/1 | 48/10 | 48/10 |
| Corrupt source, audit | 80/0 | 84/0 | 52/0 | 52/0 |

Entries are counted claim-checks (including source and audit) / erroneous binary claims. Reuse with expanded context incurs 100 additional context comparisons, 20 of which query actual SQLite runtime state. Costs of package creation, metadata discovery, maintenance, integration, and engineering labor were not measured. The alternate oracle shares the schema builder and SQLite implementation. The source fault was deliberately injected, not observed in a production system. The expanded context is a sensitivity case informed by the constructed challenge. B+ and C are identical algorithms by construction, not independently implemented methods. Equivalence is operational within this test, not a universal result. There is no demonstrated advantage of the philosophy over a mature implementation of prior ideas.

## Cycles

- 096: integrate the bounded comparison and adverse outcomes in Chapter 12, revise the P12 proposition, retain the field protocol. Four objections: one limit, one abandon, one reformulate, one defer.
- 097: reject further expansion on the same evidence. Four objections: two limit, one defend, one defer. Preserve the distinction between source validation and local applicability. A dependency map cannot protect against an omitted dependency.

The first benchmark assertion expected two misses for the incomplete-context selective policy; execution exposed four because all four additional configurations had CHECK enforcement disabled. Corrected the expected count rather than altering the cases or policy. The final runs pass; no attempt was made to hide the adverse results. Source probes, oracle, policy implementation, and analysis are by the same investigator. No independent external runner, wall-clock comparison or measured token cost.

## Validation and stop

All 29 inherited unit tests, four structural negative regressions, 17 inherited executable fixtures, and the new SQLite comparison passed. 55 research cycles, 198 recorded objections; 46 integrated and nine no-change. 169 active references. Historical defer count is not a deduplicated list of open problems. The eight decisions remain ratified, with no pending alignment. Structural success is not semantic certification or publication approval.

The next valid step is not another equivalent toy test or an expanded theoretical survey. Use independently chosen real repository tasks, independent assessment and actual cost accounting to compare meaningful distinct policies or matched human/agent workflows. Study retraction propagation and evidence retention when a source premise is later defeated, which this implementation does not measure. If no distinct advantage is found, keep the conceptual critique without claiming a superior engineering methodology.

Release rendering: 149 pages; inspected the changed section and checked text-span right edges on all pages (no span crossed the page width minus 35 points).
