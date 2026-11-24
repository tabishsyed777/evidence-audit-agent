# Evidence Audit Agent

Audit a single-valued claim against every matching record for a specified revision. Distinguish support, contradiction, conflicting sources and missing evidence while preserving all relevant citations.

## Quick start

From this directory, run these commands with Python 3.12 or 3.13. The example corpus is fictional and runs offline with the standard library.

```sh
python3 core.py ask 'Audit archive window = 30 days @ r1'
python3 core.py build data/source.json snapshot.json
python3 core.py ask 'Audit archive window = 60 days @ r1' --snapshot snapshot.json
python3 -m unittest discover -v
python3 evaluate.py
```

## Asking questions

Use “Audit archive window = 30 days @ r1”. Audit the same claim at r2 to surface conflicting sources.

## Using your own sources

Use the records in `data/source.json` as a schema example. Supply unique citation IDs and usable source locators. Build a new snapshot after additions, edits, or deletions. A successful build atomically replaces the previous snapshot. Results contain the answer, retrieval method and source locators. Unsupported queries return `insufficient_evidence`.

Claims use explicit subject, value and revision. Contradiction assumes a single-valued attribute. Normalize synonymous values before ingestion. This is a structured evidence auditor rather than a general natural-language fact checker.

See [QA.md](QA.md) for measured results, review status and release limits.
