# v0.60 research edition — publication audit

**Release audit completed December 29, 2026.** The owner has authorized publication under their name with CC BY 4.0 and Apache-2.0 licensing. No DOI, ISBN, or independent peer-review status has been asserted. Repository visibility is verified separately during deployment.

## Inventory and provenance

The latest located book was v0.60-research, editorial cycle 143, with a separate Markdown reader export, PDF, and a working-tree snapshot containing 609 tracked files and 170 private historical commits. The source harness assembled the saved v0.60 Markdown byte-for-byte. The new reader manuscript differs from that source only in the authorized real-name byline. It preserves 13 chapters, appendices, 13 mapped propositions and 201 bibliography records.

All current tracked working-tree paths are represented, except the source README is archived under a new path and the private editorial portrait is replaced by a withholding notice. The experiment source, frozen results, protocols, historical record files, internal reviews, and research notebook are retained. Thirty-seven separate Library retrospective files (47–140) and the standalone learning-reuse protocol are included in addition to the archive's own retrospectives and review records. Older notebook copies surfaced by fuzzy search are not substituted for the latest notebook. Original unmodified sources remain private.

## Privacy and confidentiality

The original Git object database/reflogs/hooks are not distributed. A private editorial portrait contained invented biographical material; its private text is withheld. One source-note conversation-intake section contained private dated summaries and an unverified workplace-related lead; a non-identifying research summary replaces it while external source notes remain. The prior editorial byline and temporary build paths are sanitized. The author byline is Ricardo Medeiros. The original source hashes and candidate hashes for these transformations are documented in `archive/publication-provenance.json`.

Pattern scanning of the complete current text tree and supplemental retrospectives found no recognized API keys, private-key markers, token patterns, literal credential assignments, URL credentials, email addresses, or the tested personal/employment indicators. Local-path matches in the remaining candidate were public citation URLs, not workstation paths. The HTTP adapter intentionally reads user-supplied environment variables and requires explicitly configured runner invocation. Offline validation did not invoke network adapters or paid models. Automated scans are not proof of absence of secrets or intellectual-property restrictions.

## Reproducibility

| Check | Result |
|---|---|
| Source book structure and reader Markdown | Passed; exact match to the saved v0.60 reader export |
| Source historical inquiry/consequence/dialectic/synthesis integrity | Passed with original private history (101/20/4/4 records) |
| Candidate book structure and publication-record checks | Passed; public snapshot check explicitly does not verify withheld commits |
| Original source and public candidate unit tests | 87 passing tests across experimental, inquiry, consequence, dialectic and synthesis suites |
| Structural mutation regression | 4 deliberately invalid cases rejected |
| Deterministic fixtures | 19 reproduced byte-for-byte |
| Conceptual agency apparatus self-test | Reproduced byte-for-byte; 3,521 cross-checked queries, no live trials |
| Cumulative scripted replay and worker pilot | Ran successfully; not live-model comparison |
| Frozen SQLite benchmark | Passed: Python 3.13 with SQLite 3.46.1; byte-for-byte reproduction of frozen result |
| External live-model and independent comparative studies | NOT RUN |

The inquiry harness's malformed-input validation was moved before strict historical-integrity preflight. The source checks and published integration gate remain required for every valid proposal; a probe confirmed that a valid request stops before model invocation when its strict gate fails. The public snapshot validator validates record schemas and explicit old/new digest transformations but does not claim the 91 private baseline identifiers were independently reconstructed. Proposal workflows that require unavailable historical baselines fail closed. A future public-lineage migration needs a separate reviewed design, not a silent bypass.

## Reader-format verification

Markdown was rebuilt from source. HTML and EPUB were generated using Pandoc. EPUB ZIP integrity and author metadata passed. XeLaTeX format generation was unavailable in this audit environment, and the installed Chromium wrapper had no rendering executable. Rather than invent a fresh typeset PDF, the existing v0.60 PDF was modified at the title-page byline only, author metadata updated, and its embedded original Content Credentials attachment withheld because it referred to the pre-edit original bytes. The original PDF remains preserved privately. No claim is made of reissuing the original credential.

The derivative has 154 pages, no embedded attachments, no old byline in parsed page text, and unchanged page text and rendered pixels for pages 2–154. Its link destinations and outline count match the original. The changed first page was visually inspected. The source reproduction script retains a fresh XeLaTeX path on an appropriately provisioned machine.

## Rights and evidence scope

The archive includes author-generated prose, code, constructed data, source notes and citations, not a deposited corpus of third-party PDFs. Targeted quote/attachment/filename checks were performed. This is not a line-by-line legal rights clearance or verification of all 201 bibliographic sources. In particular, limited-access sources retain their declared scopes and unpublished material must not be relicensed without rights confirmation. The author approved the explicitly scoped license grant in `LICENSE.md`. The original code and prose are licensed separately, and third-party materials and the private archive are expressly excluded. Targeted review found no deposited third-party corpus or identifiable separately licensed bundled software; this is not an exhaustive legal rights clearance.

## Release disposition

- Owner authorization and licensing: confirmed December 29, 2026, for this audited open research edition; the exact manuscript text and real-name byline were retained.
- Confidentiality: release uses the sanitized public snapshot, not the private history. The original historical verification was performed against the private source; public verification makes no claim to access those commits. The strict historical integration paths remain fail-closed. New public-lineage integration requires a separately reviewed migration. Public packets, record inspection, fixtures, and offline validation remain available.
- Reproduction: exact SQLite 3.46.1 was located and the frozen benchmark replayed successfully alongside the other fixtures. No model providers were called; no independent experiments were commissioned. These are substantive evidentiary limits, not failed release checks.
- Rights: author-authorized license scope is limited to owned original material; excluded works retain their terms. No legal or independent academic certification is claimed.
- Distribution: publish only the reviewed sanitized tree. Validate the remote tree against the local manifest before changing visibility. The private history, original credentialed PDF and private notes are not distributed.

This audit supports an inspectable open working manuscript, not a certification that the book is proven, independently peer-reviewed, universally safe to publish, or free from all legal and security risks.
