# Run the worker study

Requires Python 3.10+ and the adjacent cumulative_factory.py. From the repository root:

```
python experiments/worker_trial.py --pilot --out /tmp/pilot-119.json
python -m unittest discover -s experiments -p test_worker_trial.py
```

For an externally configured OpenAI-compatible endpoint, set `FACTORY_CHAT_COMPLETIONS_URL` to the exact chat completions URL, `FACTORY_MODEL` to the model name and `FACTORY_API_KEY` in your environment if required. Do not put credentials in tracked files. The example adapter requests a maximum output budget; the provider must support the configured request fields. It has not been tested against a live endpoint. It returns raw model output and provider usage (when supplied); missing usage is unknown.

```
python experiments/worker_trial.py --runner 'python experiments/model_http_adapter.py' \
  --public /path/to/new/public.json --oracle /path/to/new/oracle.json \
  --manifest /path/to/new/manifest.json --attempts 2 --max-tokens 2048 \
  --seed 231 --out /tmp/trial-231.json
```

The public file is a list of objects with `task` and `outputs`. The private file is a list per stage of 64 dictionaries keyed by the output names, ordered by `cumulative_factory.STATES`. Manifest maps the two basenames to SHA-256 file digests. Independent case authors must freeze these files before workers see the tasks. For a real confirmatory study use new cases, separate isolated workers, matched budgets, randomized arms, replicated sequences, and an independently implemented mature conventional arm. Only public packets may leave the evaluator; local subprocesses are not a sandbox. Never trust arbitrary runners. The example HTTP adapter does not send the oracle, but the trusted local process could access it. Provider context, usage, costs, and isolation require external verification. Logs may contain sensitive domain information. The included fixture is already exposed and must not count as held-out evidence. This runner tests restricted Boolean representations, not general-purpose programming.
