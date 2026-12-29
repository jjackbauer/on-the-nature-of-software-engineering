# Executable SQLite transfer comparison (cycles 096–097)

Run `python experiments/sqlite_transfer_benchmark.py` on Python with SQLite 3.46.1 (the script rejects a different engine version; regenerate the source only for a separately declared run). The original four source results and dependency map were committed in `e8f9425` before the challenge suite. The suite is constructed by the same investigator; it is neither blinded nor an independent holdout. Twenty target databases use real SQLite operations: sixteen combinations of four schema/configuration features and four additional cases with runtime CHECK enforcement disabled. Four binary claims per database are scored against an alternate SQL oracle (different input values, row counts, rollback); the oracle shares the SQLite engine and schema builder. It is not independent human adjudication. The probes assess only these particular SQL operations, not universal correctness or deployment readiness.

## Policies
- A (fresh): run all four local probes for each database.
- B (whole package): reuse the source observation only if all declared context properties match, otherwise rerun the complete package. This is one conservative package policy, not a reconstruction of Basili's actual method.
- B+ (mature selective reuse): inspect the same context as B, rerun claims whose relevant preconditions differ, preserve unaffected claims.
- C (explicit provenance): operationalize the book's proposal with a per-claim dependency map and source recheck. B+ and C deliberately use the same selection algorithm and information; their equality is a negative distinctiveness control, not an independent implementation or a statistical equivalence finding. No automatic retraction propagation or dynamic discovery of dependencies was implemented.

All reuse policies get the same optional source audit, and the same expanded context observation (actual PRAGMA query). The original context descriptor is supplied by construction, not discovered from arbitrary repositories. Four scenarios: valid source with incomplete metadata; expanded metadata; expanded metadata with one deliberately inverted source claim and no audit; same injected defect with audit. The expanded context is a post-design sensitivity test, not a held-out discovery. Source audit uses the alternative oracle at the source, not the target results. All methods share the target oracle for scoring only. Each source probe, each audited claim and each local probe count as one claim-check; count metadata comparisons separately (some are in-memory comparisons, one is a SQL query). Oracle scoring operations excluded equally. No wall-clock or actual engineering labor estimate. Packaging, authoring, context discovery, maintenance, memory, integration and future retraction costs unmeasured. No conversion of probe counts to cost without a justified model. The source investigation cost is included in every reuse run; no amortization across scenarios.

## Results
Each method receives 80 binary claims (20 x 4). Entries: claim-checks including source and audit / wrong claims.

| Scenario | A | B | B+ | C |
|---|---:|---:|---:|---:|
| Valid source, incomplete context | 80/0 | 80/1 | 48/4 | 48/4 |
| Valid source, expanded context | 80/0 | 84/0 | 52/0 | 52/0 |
| Injected source error, no audit | 80/0 | 80/1 | 48/10 | 48/10 |
| Injected source error, audit | 80/0 | 84/0 | 52/0 | 52/0 |

For the expanded audited cases, selective reuse uses 35% fewer counted claim-checks than fresh inquiry (52 vs 80), but incurs 100 context comparisons, including 20 additional database queries for the runtime flag. The whole-package policy uses 84 checks plus the same metadata comparisons. A hypothetical equal cost per claim-check would leave a margin of 28 such units for all other reuse costs; these costs have not been measured. The omitted runtime dependency defeats even a correct source and explicit tracking. The injected source error reaches ten target claims under selective reuse, and an audit of the original source prevents those errors. Neither number measures the frequency of errors outside the suite. The operationalized strong rival equals C by construction; no empirical incremental utility or philosophical novelty follows.

The broader prospective comparison in `learning_reuse_protocol.md` is still outstanding: real project tasks, independently selected holdout, independent assessor, actual costs, retraction, and matched model executions. Do not infer a field result from this executable lab.
