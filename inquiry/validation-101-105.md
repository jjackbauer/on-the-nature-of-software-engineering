# Executed validation — v0.38-research

Baseline `0fd556c`; post-edit working tree subsequently committed on the new branch.

| Command / check | Baseline | Post-edit |
|---|---|---|
| git fsck --no-dangling | PASS | PASS |
| python harness/book.py check | PASS | PASS (13 chapters, 13 propositions, 169 sources; 0 pending alignment) |
| python harness/inquiry.py check | PASS (58 research cycles) | PASS (63 research cycles) |
| python harness/regression.py | 4 invalid fixtures rejected | 4 invalid fixtures rejected |
| python -m unittest discover -s inquiry -p test_*.py | 29 tests passed | 29 tests passed |
| python harness/book.py build / release render | PASS (build) | PASS (PDF 126 pages) |
| git diff --check | clean | clean |
| git diff --exit-code baseline -- alignment constitution manuscript/references.md experiments | n/a | identical tracked files |

## Experiments actually rerun — SQLite 3.46.1

Each command `python experiments/<filename>` exited zero before and after the edit. Stdout SHA-256 identical between runs; committed result files unchanged. These are deterministic regression checks, not new samples or independent corroboration.

| Script | Post-edit stdout SHA-256 |
|---|---|
| `access_fixture.py` | `dc421223b5203d6c4bc4c03c66bb2bb6e1eccf4f0479c2ad1a73ab4d0748149e` |
| `closure_fixture.py` | `d6e5e5211df006a0bcd78c1a0d9963195cfd3fe34023cf0fc93f739552890f58` |
| `contestability_fixture.py` | `3898ca4ade7d15fdda17e1b095440158d5e5e84f5995d0754099a1b527487582` |
| `control_fixture.py` | `a1837a3cb8455f9bd0b4058e245b4fb0bf38893e7424d0d398afca360e0fddc0` |
| `cost_fixture.py` | `af948279b135e466dce272a3a2b18196b6a85fc628a202472366f625d7281db9` |
| `decision_premises_fixture.py` | `81c809788d824126abbb94a0ae12be54c1201f0056bf980b71fb302be9c50137` |
| `distribution_fixture.py` | `2afb96233f2722a2da0c8d236b36f273c78001dab3053d4653dcd267422c6eee` |
| `endogenous_conditions_fixture.py` | `efead9393e2e5bbdc02d3a3766cb39a323e588b29ce114daf28c4875cb497ff2` |
| `hypothesis_space_fixture.py` | `3c4ebae386220f3f5a9e1becf9729310b06d277537cd5a1446627bb3810a5857` |
| `jurisdiction_fixture.py` | `b90ecea833adb06df59ddc3a71de0a91992b5d09651ae4eb478717b950c5ecef` |
| `learning_reuse_fixture.py` | `3b8516a05233251b8deee16b17a99c709fea468e093ea4153e038354c8db6117` |
| `observability_fixture.py` | `4a749031eb991c31bc232557bc991a621cc49a7adf22cd224006e9900ec4b861` |
| `oracle_fixture.py` | `d429c7fe7be5fe70ef64705028e65b910195320eb0dbf109dfabdad7bd3dcdbb` |
| `recovery_fixture.py` | `afac317892f9eb45018c763279d827f452037673060058ad3c0c8c193cba668a` |
| `rule_interpretation_fixture.py` | `4a44bdfaad533b83266c492d2eb63becfb86bbfa7a2d9e7018b8d8c383432504` |
| `sqlite_transfer_benchmark.py` | `3515c04ad44cff2f9aa4bf1431200005d5002bc9add249c0ebd52954765ed71e` |
| `trajectory_fixture.py` | `c754fcc31c1c1162c067cb66bbacb14c97bf17a8bca55a31cfaad655db3c6a78` |
| `warrant_fixture.py` | `a012514dda29b1567ece6c2d6160e17d16cfa43d6eadaebe0b173631f6b42f6e` |

## Limits

G1 and inquiry checks do not certify semantic adequacy, novelty, external validity or release gates G2–G8. No external model runner, independent readers, fresh primary-source audit, field study or new experiment. No token or cost estimate available. PDF sampled at title/contents, Chapter 9 opening and bibliography end. All 24 lenses are manually recorded same-model interpretations, not separate agents.
