# On the Nature of Software Engineering

**A critique of its ends, methods, and material conditions**

Ricardo Medeiros | v0.60-research | Open research edition

Engineering is accountable to the transformation it undertakes, not to the volume of artifacts it leaves behind. This open research monograph investigates why software production institutions can preserve the conditions that make their work necessary, how automation redistributes productive capacity, and how engineering can submit its own means to criticism and replacement.

## Read the book

- [Reader edition (Markdown)](reader/book.md)
- [Reader edition (HTML)](reader/book.html)
- [Reader edition (EPUB)](reader/book.epub)
- [Reader edition (PDF)](reader/book.pdf)
- [Manuscript source](manuscript/)
- [Arguments and objections](arguments/graph.json)
- [Evidence and source-access ledger](research/evidence.json)

## Investigate the argument

| Path | Contents |
|---|---|
| `experiments/` | Constructed fixtures, protocols, saved outcomes, executable comparison machinery |
| `harness/` | Research, proposal, verification and editorial workflows |
| `inquiry/`, `reviews/` | Proposition-level inquiry, objection dispositions, review records |
| `retrospectives/` | Supplemental standalone retrospectives, cycles 47–140 |
| `consequence/`, `dialectic/`, `synthesis/` | Research overlays and their records (not mandatory for all inquiry) |
| `alignment/`, `constitution/` | Authorial decisions and working commitments |
| `archive/` | Historical README and publication provenance, not the private Git database |

## Reproduce locally

Python 3.10+; the core harness uses the standard library. Run from the repository root:

```sh
python harness/book.py status
python harness/book.py check
python harness/regression.py
python harness/publication_check.py
python -m unittest discover -s experiments -p 'test*.py'
python -m unittest discover -s inquiry -p 'test*.py'
python consequence/test_consequence.py
python dialectic/test_dialectic.py
python synthesis/test_synthesis.py
python harness/reproduce_offline.py
python harness/book.py build
python harness/book.py packet 01
python experiments/cost_fixture.py
```

For the exact frozen SQLite benchmark, use a Python interpreter linked to SQLite **3.46.1** (`python -c "import sqlite3; print(sqlite3.sqlite_version)"`). The final audit reproduced this benchmark byte-for-byte using Python 3.13 with that SQLite version. Do not silently regenerate historical inputs or call a different-version execution a replication. The external model adapter is opt-in; the offline checks require no provider accounts, paid inference or credentials. Do not run arbitrary runner commands or transmit confidential tasks.

### Limits of the public export

The private source history was checked at its v0.60 snapshot. It is intentionally not distributed: it contains private editorial content and historical author-intake material. Original record hashes and baseline commit references remain historical provenance, not fabricated new history. The original strict `inquiry.py check`, `consequence.py check`, `synthesis.py check` and some history-dependent proposal paths may reject the isolated publication tree. The separate `publication_check.py` checks public record structure and declared editorial transforms, **not the inaccessible historical Git commits**. It does not authorize integration or certify semantic correctness. See [audit](PUBLICATION-AUDIT.md).

This is a research manuscript, not a peer-reviewed monograph. Constructed counterexamples and scripted apparatus checks are not comparative live-agent experiments. Independent human review, broad source verification and live comparative studies are still outstanding. See [methodology](METHODOLOGY.md).

## Contribute

Criticism, alternative explanations, reproductions, counterexamples and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and [GOVERNANCE.md](GOVERNANCE.md). Authorial decisions remain attributable to the author; no agent output can establish release approval.

## License and citation

Original book, research text and data: **CC BY 4.0**. Original harness and experiment code: **Apache-2.0**. See [license scope](LICENSE.md), [citation metadata](CITATION.cff) and [publication audit](PUBLICATION-AUDIT.md). Third-party material is excluded from the grant. This edition does not claim peer review or independent replication.
