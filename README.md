# PostgreSQL ELT Pipeline with Data Quality Controls

> Synthetic learning project built in December 2026 for internship preparation. All data is synthetic; no real customer, financial or company data is used. The demo runs on the Python standard library only, while the architecture notes describe the production version (PostgreSQL, Python, SQL, Docker).

## Overview

Modelled staging and core transaction tables with idempotent upserts keyed by transaction identifier, so reprocessed files update records safely instead of creating duplicates in reporting data.

## Architecture

```mermaid
flowchart LR
    A[Synthetic input data] --> B[Ingest and validate]
    B --> C[Core logic in main.py]
    C --> D{Confidence and quality checks}
    D -->|pass| E[Structured output and metrics]
    D -->|fail| F[Human review queue]
    E --> G[Monitoring and evaluation]
    F --> G
```

## What it does

- Modelled staging and core transaction tables with idempotent upserts keyed by transaction identifier, so reprocessed files update records safely instead of creating duplicates in reporting data.
- Added quality gates for missing identifiers, zero amounts and absent booking dates, quarantining faulty rows with explicit reasons while valid records continue flowing to analysts.
- Reconciled loaded totals against source control totals after every run and alerted on differences, freshness delays and schema changes before dashboards consumed incomplete finance data.

## Run

```bash
python3 main.py
python3 -m unittest -v
# or: make test
```

## Metrics and evaluation

- Correctness is covered by three unit tests in `test_main.py` for the happy path, edge cases and failure routing.
- Production metrics to track: accuracy against labelled samples, human review rate, latency, error rate and drift over time.

## Limitations

- Standard library demo only; production would add real connectors, persistence, authentication, logging and alerting as described in `ARCHITECTURE.md`.
- Rule based logic stands in for hosted models and services so the project runs anywhere without API keys or cost.
