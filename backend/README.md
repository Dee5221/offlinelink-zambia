# Backend — OfflineLink Zambia

**Status:** Initial FastAPI, SQLAlchemy domain model and Alembic migration foundation committed; runtime and database verification pending.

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

## Current foundation\n\nThe repository currently includes the FastAPI application entry point, versioned health endpoint, SQLAlchemy mappings for Farmer, Farm, Crop and Observation, Alembic configuration and the initial schema migration. These files have not yet been verified against a running PostgreSQL instance.\n\n## Planned structure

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

This is the intended structure. Only files currently committed in the repository should be treated as existing implementation.
