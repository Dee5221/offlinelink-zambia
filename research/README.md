# Research Tooling — OfflineLink Zambia

**Status:** Planned research workspace; implementation not started.

## Responsibilities

- Deterministic synthetic agricultural dataset generation.
- Equivalent logical workload generation for both synchronization methods.
- Workload scenarios: operations across many records and repeated edits to fewer records.
- Controlled network profile execution using Linux namespaces and `tc/netem`.
- Capture request-body bytes and total network traffic separately.
- Record requests, attempts, retries, completion rate and verified synchronization time.
- Compare actual central state with deterministic expected state.
- Preserve raw evidence and reproducible trial metadata.
- Export machine-readable results for analysis.

## Research integrity

Use synthetic records only. Do not place real farmer personal data in test fixtures, logs or experimental exports.

A successful HTTP response is not sufficient evidence of verified synchronization completion. Apply the acceptance rules in `docs/sync-protocol.md` and `docs/test-plan.md`.
