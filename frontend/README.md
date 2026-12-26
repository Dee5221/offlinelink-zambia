# Frontend — OfflineLink Zambia

**Status:** Scaffold documentation only; frontend implementation not started.

## Responsibilities

The frontend will provide the field-officer user interface, local-first agricultural record workflows, IndexedDB persistence, pending-operation queue and synchronization status display.

## Required implementation boundaries

- React and TypeScript.
- IndexedDB for durable local records and pending operations.
- Local record capture must work without central API connectivity.
- Each logical edit creates a durable operation with a stable UUIDv4 ID.
- Full-record operations preserve their own immutable snapshot at creation.
- Change-log mode creates one change entry per logical operation.
- Retries reuse the original operation ID and payload.
- Server resource endpoints are read-only for field-officer workflows; changes flow through synchronization endpoints.
- UI state must distinguish pending, in-progress, processed, rejected and failed outcomes without treating an HTTP response alone as proof of processing.

## Planned structure

```text
frontend/
├── src/
│   ├── app/
│   ├── components/
│   ├── features/
│   ├── lib/
│   ├── storage/
│   ├── sync/
│   └── types/
├── tests/
└── package.json
```

This is the intended structure, not a claim that these modules already exist.
