# Preregistered representation and reconstruction study (cycle 120)

The primary comparison is **fixed initial graph vs revisable graph vs conventional pure Python functions with freely refactorable helpers**. All arms see the same public history, obligations, fields, attempt cap, requested output-token limit and timeout. The initial fixed graph can choose helpers, but their definitions cannot change after acceptance; outputs can change. This is an intervention on representational permission, not a comparison of people and machines. The conventional arm is a deliberately bounded source-code comparator; it is not a mature general-purpose repository with tools, tests, libraries and years of history. Python proposals are parsed and evaluated in an explicit bounded AST interpreter, never executed as arbitrary source.

## Before any confirmatory run

1. A domain expert independent of the worker and this book must supply new task sequences and a separately implemented oracle. Use the v0.47 `worker_trial` public/oracle schema only for this six-Boolean-variable study. Do not reuse the published example as held-out evidence. Include obligations that require revising a useful concept and obligations for which an ordinary implementation is better. Avoid selecting tasks after seeing results.
2. Freeze the case and plan, publish or escrow the printed digest before worker execution. Specify the provider/version, isolation method, sampling settings, budget accounting, and smallest worthwhile effect in an external preregistration. Use multiple independently authored task families and treat sequence, not individual Boolean states or repeated calls, as the inferential unit. Repetition on one sequence measures variation only on that sequence. Do not pool exploratory cases into a confirmatory estimate.
3. Start each arm and recovery phase in a fresh model context. A trusted HTTP adapter passes only the public packet; a local runner is NOT a sandbox and could read oracle files. Do not send confidential data. Keep the private oracle/evaluator separate from workers. The model endpoint must actually support the requested limit; log missing usage as missing, and measure full labor, review, migration, recovery and infrastructure costs outside this finite tool. Randomized order is not blinding of representation. Provider-side independence and budget enforcement require verification outside this harness.

```bash
python experiments/reconstruction_study.py freeze --public new/public.json --oracle new/oracle.json --plan new/plan.json --repetitions 10 --attempts 2 --max-tokens 2048 --timeout 120 --recovery
# Record the printed plan digest in a separate preregistration record.
# Set FACTORY_CHAT_COMPLETIONS_URL, FACTORY_MODEL and (if required) FACTORY_API_KEY securely.
python experiments/reconstruction_study.py run --public new/public.json --oracle new/oracle.json --plan new/plan.json --plan-sha256 RECORDED_DIGEST --runner 'python experiments/model_http_adapter.py' --out new/result.json
```

## Outcomes and interpretation

Primary outcome: each arm's completion of the full sequence within the attempt cap. Report paired per-sequence success differences and uncertainty across independent sequences; retain incomplete sequences, invalid proposals, timeouts and retries. Do not average only successful runs. Secondary outcomes: attempts, raw provider usage (if complete), wall time, and separate end-to-end maintenance costs. The requested per-attempt maximum is not a measured or enforced total-token cap. The tool records provider usage and raw adapter responses; no automatic cost inference.

Optional recovery phase: after each arm completes, independently ask two fresh workers to restore the final obligations given identical public task history, with versus without the final artifact. Randomize condition order, preserve the same attempt cap, and do not share one recovery response with the other. This tests **artifact-withdrawal recovery under a complete stipulated history**, not actual provider loss, disaster recovery or recovery from an incomplete domain description. Recovery is conditional on prior completion: report denominator and failure separately. A real deployment comparison must also test operational restoration, migration, state continuity, incident response, authorization and retained evidence. Distinguish replacing a representation from reconstructing a running service.

Run local regression tests: `python -m unittest discover -s experiments -p test_reconstruction_study.py`. The tests use the exposed cycle-119 oracle and scripted responses, not model workers. No external provider has been contacted in cycle 120.
