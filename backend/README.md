# Backend — OfflineLink Zambia

**Status:** Scaffold documentation only; backend implementation not started.

## Responsibilities

The backend will provide the FastAPI application, API routing, domain validation, PostgreSQL persistence, synchronization processing, idempotency enforcement and structured error responses.

## Required implementation boundaries

- API prefix: `/api/v1`.
- Health endpoint: `/api/v1/health`.
- PostgreSQL is the central persistence store.
- UUIDv4 identifiers and UTC-aware timestamps follow the approved data dictionary and API contract.
- Field-officer resource endpoints are read-only.
- Field-officer mutations are submitted through the synchronization endpoints.
- Operation identity, receipt and corresponding data mutation must be atomic.
- Synchronization behavior must follow the accepted ADR and `docs/sync-protocol.md`.

## Planned structure

```text
backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
├── migrations/
└── pyproject.toml
```

This is the intended structure, not a claim that these modules already exist.
