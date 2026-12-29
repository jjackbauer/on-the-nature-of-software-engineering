# Cumulative domain inquiry factory — local research prototype

Python 3.10+; standard library only. Run from repository root:

```sh
python experiments/cumulative_factory.py --out /tmp/domain-replay
python experiments/test_cumulative_factory.py
```

Choose a new output directory for each run. Four scripted arms compare conventional fresh tables, conventional versioned retention, revisable rule DAG with structural keys, and the same DAG with normalized keys. Five sequential tasks change a finite settlement domain. Each arm writes versioned proposals (DAG), accepted snapshots and current state; `results.json` reports fresh table entries, retained tables, exhaustive acceptance comparisons, query parity and explicit failure probes. `state.json` contains the accepted representation, current decision tables, prior cached tables, and derived semantic queries. For a particular stage inspect `state-stage-N.json`. State entries are ordered by the six Boolean fields in `FIELDS`, in lexicographic False/True product order. There are 64 states, 384 directed flip checks per output, plus ordered inter-output implications. The query layer computes these from tables, not syntax.

## Connect model workers

```sh
python experiments/cumulative_factory.py --out /tmp/domain-model-run \
  --runner 'python /path/to/trusted_model_adapter.py' \
  --flat-runner 'python /path/to/trusted_model_adapter.py'
```

These add two model arms; scripted comparators remain. Both adapters receive one JSON object on stdin with current task text, fields, required outputs, previous accepted state and proposal contract. Emit only a JSON object containing `defs` and `outputs` on stdout. `defs` can be empty; the flat arm must keep it empty. Expressions accept Boolean literals, field or definition names, `["not", x]`, `["and", x, y, ...]`, `["or", x, y, ...]`. Shared definitions allow the revisable arm to introduce concepts. The worker receives historical accepted data, not future task text or oracle tables on stdin. The evaluator validates expressions and rejects cycles, unknown references, invalid operators, malformed output names and excessively large expansions. Proposals are data, not executable code. All decisions are independently rechecked against a frozen separately written finite oracle. A rejected proposal does not update `state.json`; the arm stops. A new run is needed to retry. Accepted writes are individually atomic on a local filesystem; there is no multiwriter locking or crash-transaction guarantee across snapshot and pointer. No live deployment.

**Trust boundary:** a locally launched adapter can read files, invoke processes and use network/credentials; this CLI is not a security sandbox. Use only a trusted adapter. The runner timeout bounds waiting, not token spend. The fixture and task sequence are publicly visible in this repository, so real trials require separate blinded tasks, external isolation, independently authored criteria, matched budgets/usage logging and actual conventional code maintainers. The two model interfaces compare flat and revisable Boolean representations, not general-purpose software engineering. The provided test uses a mock adapter, not an LLM. No real model comparison, provider exit, field evidence or cost measurement is claimed. Do not equate retained tables with independent domain knowledge outside the stipulated finite domain.
