# OfflineLink Zambia — API Contract Specification

**Project:** OfflineLink Zambia  
**Research title:** Design and Experimental Evaluation of an Offline-First Agricultural Data Collection Application for Unstable and Low-Bandwidth Network Conditions in Zambia  
**Document type:** API Contract Specification  
**Status:** Revised for approval  
**Version:** 0.4  
**Date:** 26 December 2026

---

## 1. Introduction

### 1.1 Purpose

This document defines the application programming interface (API) contract for OfflineLink Zambia.

It establishes the conventions, endpoint inventory, identifier formats, timestamp standards, data exchange principles, resource access boundaries and error-handling expectations governing communication between the frontend application and backend server.

The contract serves as a shared technical reference for frontend and backend development. Both implementation workflows must follow the same approved contract.

### 1.2 Scope

The API supports:

- Application health monitoring.
- Agricultural record retrieval.
- Full-record synchronization.
- Change-log synchronization.
- Operation processing status and receipt retrieval.
- Structured validation and error reporting.

The application follows an offline-first approach. Field-officer record mutations must first be persisted locally and placed in the synchronization queue. Normal online connectivity must not introduce a separate direct-write path that bypasses the synchronization protocol.

### 1.3 Contract Status

The following conventions and boundaries are established:

- `/api/v1` is the canonical API prefix.
- `/api/v1/health` is the canonical versioned health endpoint.
- Agricultural resource endpoints are read-only for the field-officer application.
- Field-officer record mutations are submitted through synchronization endpoints.
- Entity identifiers use client-generated UUIDv4 values.
- Logical operation identifiers use client-generated UUIDv4 values and remain stable across retries.
- Timestamps use UTC ISO 8601 representation.
- Agricultural entity definitions follow `data-dictionary.md`.
- API errors use a structured JSON envelope.
- DELETE operations are excluded from the initial API scope.

Detailed synchronization request and response structures, receipt structures, HTTP error mappings and authentication implementation details remain subject to their respective specifications and approval.

---

## 2. Contract Principles

### 2.1 JSON Communication

The application API uses JSON request and response bodies over HTTP.

Request and response structures must be documented and validated.

### 2.2 API Versioning

The canonical application API prefix is:

`/api/v1`

New application endpoints must use this prefix unless an approved architectural decision establishes otherwise.

### 2.3 Stable Identifiers

Agricultural entity identifiers and synchronization operation identifiers use UUIDv4 values.

Identifiers must remain consistent across frontend persistence, synchronization submissions and backend processing.

### 2.4 Timestamp Standard

Timestamps use ISO 8601 with UTC timezone information.

Example:

`2026-11-11T08:30:00Z`

The frontend and backend must apply the same timestamp interpretation.

### 2.5 Validation

Request data must be validated before it is accepted for processing.

Invalid data must produce a documented structured error response.

Agricultural field validation must follow the approved `data-dictionary.md`.

### 2.6 Contract Consistency

Frontend types and backend schemas must represent the same API contract.

A change to field names, requiredness, identifier types or response meaning must be reflected in this document and the affected implementation tests.

### 2.7 Synchronization Integrity

Client-generated operation identifiers must remain stable across retries.

A successful HTTP response must not automatically be interpreted as verified synchronization completion.

### 2.8 Local-First Mutation Boundary

The field-officer application must not mutate central agricultural records through ordinary resource endpoints.

All field-officer record changes must follow the local-first workflow and be submitted through the applicable synchronization mechanism.

This boundary applies whether the client is offline or online.

---

## 3. API Endpoint Inventory

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health` | Canonical versioned API health check |
| GET | `/health` | Optional unversioned deployment convenience endpoint |
| GET | `/api/v1/farmers` | List farmer records |
| GET | `/api/v1/farmers/{farmer_id}` | Retrieve a farmer record |
| GET | `/api/v1/farms` | List farm records |
| GET | `/api/v1/farms/{farm_id}` | Retrieve a farm record |
| GET | `/api/v1/crops` | List crop records |
| GET | `/api/v1/crops/{crop_id}` | Retrieve a crop record |
| GET | `/api/v1/observations` | List observation records |
| GET | `/api/v1/observations/{observation_id}` | Retrieve an observation |
| POST | `/api/v1/sync/full-record` | Submit a full-record synchronization batch |
| POST | `/api/v1/sync/change-log` | Submit a change-log synchronization batch |
| GET | `/api/v1/sync/operations/{operation_id}` | Retrieve operation processing status or receipt |

The unversioned `/health` endpoint is optional and intended only as a deployment convenience. `/api/v1/health` remains the canonical application health endpoint.

### 3.1 Resource Access Rules

Agricultural resource endpoints are read-only in the initial field-officer API.

The following rules apply:

- GET endpoints may retrieve agricultural records.
- Resource POST endpoints are not part of the initial field-officer API.
- Resource PATCH endpoints are not part of the initial field-officer API.
- Resource DELETE endpoints are excluded.
- Field-officer record creation and modification must be submitted through synchronization endpoints.

The backend must not expose an alternative ordinary field-officer write path that bypasses the synchronization protocol.

### 3.2 Research and Administrative Operations

Research dataset preparation, database seeding, test fixture creation and other administrative operations may require controlled write access.

Such operations must be separated from the ordinary field-officer API workflow.

They must not be used as an alternative field-officer synchronization mechanism or introduce uncontrolled mutations during experimental trials.

If an administrative API is required, its endpoints, access restrictions and experimental safeguards must be specified separately before implementation.

### 3.3 Endpoint Scope Control

The initial API must not introduce additional operations outside the approved research requirements without review.

DELETE endpoints are excluded from the initial API scope.

Pagination is deferred unless justified by actual requirements or implementation evidence.

---

## 4. Identifier Conventions

### 4.1 Entity Identifiers

All supported agricultural entities use client-generated UUIDv4 identifiers.

| Entity | Identifier |
|---|---|
| Farmer | `farmer_id` |
| Farm | `farm_id` |
| Crop | `crop_id` |
| Observation | `observation_id` |

The identifier must remain unchanged between local persistence and central synchronization.

### 4.2 Operation Identifiers

Each logical synchronization operation receives a client-generated UUIDv4 operation identifier.

The identifier must:

- Be created once for the logical operation.
- Be stored with the local operation.
- Remain unchanged during retries.
- Be submitted to the server.
- Be used for duplicate recognition.
- Be associated with processing evidence or a receipt.

A retry must not generate a new operation identifier.

### 4.3 Identifier Scope

Database uniqueness constraints, operation identity scope and idempotency retention rules are governed by the approved synchronization protocol and database design.

---

## 5. Timestamp and Data Conventions

### 5.1 Entity Timestamp Fields

The four agricultural entities include:

- `created_at`
- `updated_at`

These represent the logical creation and latest modification times of the record.

They must be preserved through synchronization. Server receipt or processing timestamps are separate operational metadata and must not overwrite the entity's logical timestamps.

### 5.2 Date-Only Fields

The following agricultural fields use date-only values:

- `Crop.planting_date`
- `Observation.observation_date`

Date-only values use ISO 8601 calendar-date format:

`YYYY-MM-DD`

They must not be silently interpreted as UTC timestamps.

### 5.3 Optional Fields and Nullability

Optional fields must follow the approved data dictionary.

The initial model explicitly permits null values for:

- `Crop.planting_date`
- `Observation.notes`

All other domain attributes defined in the data dictionary are required and non-nullable.

The frontend and backend must agree on how nullable values are represented in requests and responses.

### 5.4 Relationships

The approved agricultural relationships are:

- A farm is associated with a farmer.
- A crop is associated with a farm.
- An observation is associated with a crop.

The backend must validate the relevant relationships before accepting persisted data.

### 5.5 Pagination

Pagination is not mandatory in the initial API specification.

If a justified requirement introduces pagination, a single consistent convention must be documented and used across applicable list endpoints.

---

## 6. Agricultural Entity Contract

The agricultural entity definitions in this section are governed by the approved `data-dictionary.md`. The API must not independently redefine or contradict those definitions.

### 6.1 Farmer

| Field | Type | Required | Nullable |
|---|---|---|---|
| `farmer_id` | UUIDv4 | Yes | No |
| `first_name` | VARCHAR(100) | Yes | No |
| `last_name` | VARCHAR(100) | Yes | No |
| `created_at` | TIMESTAMPTZ | Yes | No |
| `updated_at` | TIMESTAMPTZ | Yes | No |

### 6.2 Farm

| Field | Type | Required | Nullable |
|---|---|---|---|
| `farm_id` | UUIDv4 | Yes | No |
| `farmer_id` | UUIDv4 | Yes | No |
| `farm_name` | VARCHAR(150) | Yes | No |
| `district` | VARCHAR(100) | Yes | No |
| `created_at` | TIMESTAMPTZ | Yes | No |
| `updated_at` | TIMESTAMPTZ | Yes | No |

`farmer_id` references `Farmer.farmer_id`.

### 6.3 Crop

| Field | Type | Required | Nullable |
|---|---|---|---|
| `crop_id` | UUIDv4 | Yes | No |
| `farm_id` | UUIDv4 | Yes | No |
| `crop_name` | VARCHAR(100) | Yes | No |
| `season` | VARCHAR(100) | Yes | No |
| `planting_date` | DATE | No | Yes |
| `created_at` | TIMESTAMPTZ | Yes | No |
| `updated_at` | TIMESTAMPTZ | Yes | No |

`farm_id` references `Farm.farm_id`.

### 6.4 Observation

| Field | Type | Required | Nullable |
|---|---|---|---|
| `observation_id` | UUIDv4 | Yes | No |
| `crop_id` | UUIDv4 | Yes | No |
| `observation_date` | DATE | Yes | No |
| `observation_type` | VARCHAR(100) | Yes | No |
| `notes` | VARCHAR(2000) | No | Yes |
| `created_at` | TIMESTAMPTZ | Yes | No |
| `updated_at` | TIMESTAMPTZ | Yes | No |

`crop_id` references `Crop.crop_id`.

### 6.5 Shared Data Validation Rules

The API must enforce the approved data dictionary, including:

- UUIDv4 format for entity identifiers.
- Required and non-nullable fields.
- Maximum text lengths.
- Non-empty values for required text fields after trimming.
- Valid ISO 8601 calendar dates for date-only fields.
- UTC-aware timestamps.
- `updated_at` must not precede `created_at`.
- Valid parent-child relationships.
- Preservation of logical entity timestamps during synchronization.

The `district` and `season` fields remain free text in the initial research model.

The experimental dataset must use synthetic records and must not contain real farmer personal information.

### 6.6 Data Model Authority

`data-dictionary.md` is the authoritative source for agricultural entity fields, data types, requiredness, nullability, maximum lengths, relationships and domain validation constraints.

If a discrepancy occurs between this API contract and the data dictionary, the discrepancy must be resolved through documentation review before implementation. Frontend and backend developers must not independently choose competing interpretations.

---

## 7. Error Response Contract

### 7.1 General Principle

API errors use a consistent JSON structure.

The initial error envelope is:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Request validation failed",
    "details": []
  }
}
```

### 7.2 Error Fields

| Field | Purpose |
|---|---|
| `error.code` | Machine-readable error identifier |
| `error.message` | Human-readable error description |
| `error.details` | Additional validation or processing details |

The exact structure and allowed contents of `details` must be finalized before implementation.

### 7.3 Error Handling Requirements

The API must:

- Return structured errors for invalid requests.
- Avoid exposing internal stack traces.
- Avoid exposing secrets or sensitive server configuration.
- Distinguish validation failures from retryable processing failures.
- Provide sufficient information for the client to handle rejected synchronization operations.
- Avoid treating every server error as automatically retryable.

### 7.4 HTTP Status Mapping

The exact HTTP status-code mapping for validation errors, missing records, conflicts, duplicate operation delivery and server failures remains to be finalized.

The mapping must be documented consistently across frontend and backend implementations.

Authentication and authorization responses must also be incorporated into the final mapping once the access-control approach is approved.

---

## 8. Synchronization API Contract

Synchronization endpoints provide the write interface between the offline-first client and central server.

### 8.1 Full-Record Synchronization

**Endpoint:**

`POST /api/v1/sync/full-record`

Purpose:

Submit queued logical operations using the full-record synchronization representation.

The request must carry sufficient information to identify each logical operation and the complete record snapshot required by the approved synchronization protocol.

Each logical edit must retain its own snapshot as defined by that protocol.

### 8.2 Change-Log Synchronization

**Endpoint:**

`POST /api/v1/sync/change-log`

Purpose:

Submit queued logical operations using individual change entries.

Each logical operation must be represented by its corresponding change-log entry according to the approved protocol.

### 8.3 Shared Operation Information

Each submitted logical operation must include the information required by the approved protocol, including:

- Stable operation ID.
- Operation type.
- Entity type.
- Entity ID.
- Operation payload or change payload, depending on the selected method.
- Client creation time or sequence metadata where required.
- Protocol or version identifier.

Exact JSON structures and field constraints must follow the synchronization protocol and be incorporated into the final endpoint schemas before implementation.

### 8.4 Processing Responses

The server response must provide sufficient evidence for the client to determine:

- Which operation IDs were received.
- Which operations were accepted and processed.
- Which operations were rejected and why.
- Whether a repeated operation was recognized.
- Whether durable processing evidence or a receipt is available.

A transport-level success response alone is not sufficient to mark a logical operation as verified complete.

### 8.5 Operation Status Retrieval

**Endpoint:**

`GET /api/v1/sync/operations/{operation_id}`

Purpose:

Retrieve the processing status or receipt associated with a logical operation.

The response fields and status lifecycle must conform to the approved synchronization protocol.

---

## 9. API and Synchronization Compatibility

The API must remain compatible with the approved synchronization protocol.

### 9.1 Shared Rules

Both synchronization endpoints must follow:

- Stable operation identity.
- Equivalent logical operation ordering.
- Duplicate-prevention requirements.
- Shared retry policy.
- Processing acknowledgement requirements.
- Final-state verification requirements.
- Comparable experimental measurement rules.

### 9.2 Method-Specific Representation

The two methods may use different payload representations.

However, they must not introduce differences in the underlying logical workload or correctness expectations.

### 9.3 Frontend and Backend Compatibility

The frontend and backend must use the same:

- Endpoint paths.
- Identifier formats.
- Field names.
- Timestamp conventions.
- Request schemas.
- Response schemas.
- Error codes and response structures.
- Synchronization operation semantics.

Any incompatible contract change must be reviewed before implementation.

---

## 10. Validation and Contract Testing

The API contract must be validated through automated and integration testing.

Required validation areas include:

1. Correct endpoint availability.
2. Read-only behavior of agricultural resource endpoints.
3. Rejection or absence of ordinary field-officer resource write routes.
4. Request and response schema validation.
5. UUIDv4 identifier validation.
6. UTC timestamp validation.
7. Agricultural entity field and relationship validation against the data dictionary.
8. Structured error response validation.
9. Operation identity preservation across retries.
10. Duplicate operation recognition.
11. Synchronization receipt correctness.
12. Frontend/backend contract compatibility.
13. Final-state verification support.

Tests must be traceable to the applicable functional requirements and synchronization test scenarios.

### 10.1 Local-First Write-Path Verification

The implementation must demonstrate that:

1. A field officer can create or update a supported record locally.
2. The local change is persisted in IndexedDB.
3. A corresponding synchronization operation is retained locally.
4. The operation is submitted through the selected synchronization endpoint when connectivity permits.
5. The backend processes the operation according to the approved synchronization protocol.
6. The client updates its local operation state using valid processing evidence.

The field-officer application must not bypass this sequence through direct resource mutation endpoints.

---

## 11. Outstanding Contract Decisions

The following items remain open and must be resolved before the dependent implementation begins.

| Item | Required decision |
|---|---|
| Error status mapping | Exact HTTP statuses and error codes |
| Error details | Final structure of the `details` field |
| Authentication and authorization | Access-control approach, role permissions and protected endpoints |
| Synchronization requests | Final full-record and change-log batch request schemas |
| Synchronization responses | Processing result and receipt schemas |
| Operation lifecycle | Exact operation status definitions and mapping |
| Batch handling | Batch size and partial acceptance rules |
| Operation status retrieval | Exact status and receipt response structure |
| List endpoints | Filtering and pagination requirements, if justified |
| Administrative operations | Whether separate controlled write interfaces are required for research setup or test fixtures |

The agricultural entity field definitions, types, requiredness, nullability, lengths and relationships are no longer open decisions. They are defined in the approved `data-dictionary.md`.

Synchronization-specific decisions must be checked against `sync-protocol.md` so that the two documents do not introduce conflicting rules.

---

## 12. Contract Change Management

Any proposed API contract change must:

1. Identify the affected endpoint, field or behavior.
2. Explain why the change is required.
3. Assess its impact on frontend/backend compatibility.
4. Assess its impact on synchronization correctness and research validity.
5. Be reviewed before implementation.
6. Update this document and affected specifications.
7. Include relevant regression and integration tests.

Material changes must be recorded in `docs/decisions/`.

The frontend and backend must not independently modify the contract.

Changes to agricultural entity definitions must also be reflected in `data-dictionary.md`.

---

## 13. Document Status

This document establishes the API conventions, planned initial endpoint inventory, agricultural entity API representation and field-officer resource write boundaries.

The canonical API prefix, identifier formats, timestamp standard, read-only resource access and local-first mutation principle are established.

The agricultural entity schemas are governed by the approved data dictionary.

Exact synchronization request and response schemas, detailed error mappings and access-control implementation details remain subject to final specification and approval.

**Implementation status:** Not implemented.

**Related documents:**

- `requirements.md`
- `architecture.md`
- `data-dictionary.md`
- `sync-protocol.md`
- `test-plan.md`
- `SECURITY.md`

---

**OfflineLink Zambia — API Contract Specification**

*A shared interface agreement for consistent frontend, backend and synchronization development.*
