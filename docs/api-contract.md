# OfflineLink Zambia — API Contract Specification

**Project:** OfflineLink Zambia  
**Research title:** Design and Experimental Evaluation of an Offline-First Agricultural Data Collection Application for Unstable and Low-Bandwidth Network Conditions in Zambia  
**Document type:** API Contract Specification  
**Status:** API conventions and resource write boundaries established; detailed schemas under refinement  
**Version:** 0.3  
**Date:** 13 November 2026

---

## 1. Introduction

### 1.1 Purpose

This document defines the application programming interface (API) contract for OfflineLink Zambia.

It establishes the conventions, endpoint inventory, identifier formats, timestamp standards, data exchange principles, resource access boundaries and error-handling expectations governing communication between the frontend application and backend server.

The contract serves as a shared technical reference for frontend and backend development. Both implementation workflows must follow the same approved contract. Neither side should independently introduce endpoint paths, payload fields, identifier formats or response structures.

### 1.2 Scope

The API supports:

- Application health monitoring.
- Agricultural record retrieval.
- Full-record synchronization.
- Change-log synchronization.
- Operation processing status and receipt retrieval.
- Structured validation and error reporting.

The API is designed around an offline-first client. Field-officer record mutations must first be persisted locally and placed in the synchronization queue. Normal online connectivity must not introduce a separate direct-write path that bypasses the synchronization protocol.

### 1.3 Contract Status

The following conventions and boundaries are established:

- `/api/v1` is the canonical API prefix.
- `/api/v1/health` is the canonical versioned health endpoint.
- Agricultural resource endpoints are read-only for the field-officer application.
- Field-officer record mutations are submitted through the synchronization endpoints.
- Entity identifiers use client-generated UUIDv4 values.
- Logical operation identifiers use client-generated UUIDv4 values and remain stable across retries.
- Timestamps use UTC ISO 8601 representation.
- API errors use a structured JSON envelope.
- DELETE operations are excluded from the initial API scope.

Exact synchronization payload schemas, receipt structures, detailed error status mappings and authentication implementation details remain subject to specification and approval.

---

## 2. Contract Principles

All API development must follow these principles.

### 2.1 JSON Communication

The application API will use JSON request and response bodies over HTTP.

Request and response structures must be documented and validated.

### 2.2 API Versioning

The canonical application API prefix is:

`/api/v1`

New application endpoints must use this prefix unless an approved architectural decision establishes otherwise.

### 2.3 Stable Identifiers

Entity identifiers and operation identifiers must use the approved UUIDv4 format.

Identifiers must remain consistent across frontend persistence, synchronization submissions and backend processing.

### 2.4 Timestamp Standard

Timestamps must use ISO 8601 with UTC timezone information.

The expected representation is equivalent to:

`2026-11-11T08:30:00Z`

The frontend and backend must apply the same timestamp interpretation.

### 2.5 Validation

Request data must be validated before it is accepted for processing.

Invalid data must produce a documented structured error response.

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

The following endpoint inventory establishes the planned initial API surface.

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

The unversioned `/health` endpoint is optional and is intended only as a deployment convenience. `/api/v1/health` remains the canonical application health endpoint.

### 3.1 Resource Access Rules

Agricultural resource endpoints are read-only in the initial field-officer API.

The following rules apply:

- GET endpoints may retrieve agricultural records.
- Resource POST endpoints are not part of the initial field-officer API.
- Resource PATCH endpoints are not part of the initial field-officer API.
- Resource DELETE endpoints are excluded.
- Field-officer record creation and modification must be submitted through the synchronization endpoints.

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

All supported agricultural entities must use UUIDv4 identifiers generated by the client.

| Entity | Identifier |
|---|---|
| Farmer | `farmer_id` |
| Farm | `farm_id` |
| Crop | `crop_id` |
| Observation | `observation_id` |

The identifier must remain unchanged between local persistence and central synchronization.

### 4.2 Operation Identifiers

Each logical synchronization operation must receive a client-generated UUIDv4 operation identifier.

The identifier must:

- Be created once for the logical operation.
- Be stored with the local operation.
- Remain unchanged during retries.
- Be submitted to the server.
- Be used for duplicate recognition.
- Be associated with processing evidence or a receipt.

A retry must not generate a new operation identifier.

### 4.3 Identifier Scope

The exact database uniqueness constraints, operation identity scope and idempotency retention rules are defined through the synchronization protocol and database design.

---

## 5. Timestamp and Data Conventions

### 5.1 Timestamp Fields

The initial agricultural data dictionary includes:

- `created_at`
- `updated_at`

Additional operation and synchronization timestamps may be required by the final protocol.

All timestamp values must use UTC ISO 8601 representation.

### 5.2 Optional Fields

Optional fields must have explicitly documented nullability.

The frontend and backend must agree on whether an optional field may be omitted, supplied as null or required.

### 5.3 Relationships

The initial agricultural relationships are:

- A farm is associated with a farmer.
- A crop is associated with a farm.
- An observation is associated with a crop.

The backend must validate the relevant relationships before accepting persisted data.

### 5.4 Pagination

Pagination is not mandatory in the initial API specification.

If a justified requirement introduces pagination, a single consistent convention must be documented and used across applicable list endpoints.

---

## 6. Agricultural Entity Contract

The initial domain consists of four entities.

### 6.1 Farmer

Proposed fields:

- `farmer_id`
- `first_name`
- `last_name`
- `created_at`
- `updated_at`

### 6.2 Farm

Proposed fields:

- `farm_id`
- `farmer_id`
- `farm_name`
- `district`
- `created_at`
- `updated_at`

### 6.3 Crop

Proposed fields:

- `crop_id`
- `farm_id`
- `crop_name`
- `season`
- `planting_date`
- `created_at`
- `updated_at`

### 6.4 Observation

Proposed fields:

- `observation_id`
- `crop_id`
- `observation_date`
- `observation_type`
- `notes`
- `created_at`
- `updated_at`

### 6.5 Data Model Status

The field inventory reflects the current approved data-model direction.

The following details must be finalized in the data-model specification before implementation:

- Exact field data types.
- Required and optional fields.
- Nullability.
- String length and format constraints.
- Date validation rules.
- Relationship enforcement.
- Server-side validation behavior.

The API must not introduce additional sensitive or unnecessary farmer fields without review.

Experimental records must be synthetic.

---

## 7. Error Response Contract

### 7.1 General Principle

API errors must use a consistent JSON structure.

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

The request must carry sufficient information to identify each logical operation and the complete record representation required by the approved protocol.

### 8.2 Change-Log Synchronization

**Endpoint:**

`POST /api/v1/sync/change-log`

Purpose:

Submit queued logical operations using individual change entries.

The request must carry sufficient information to identify each logical operation and represent the corresponding change according to the approved protocol.

### 8.3 Shared Operation Information

Each submitted logical operation must include the information required by the approved protocol, including:

- Stable operation ID.
- Operation type.
- Entity type.
- Entity ID.
- Operation payload or change payload, depending on the selected method.
- Client creation time or sequence metadata where required.
- Protocol or version identifier.

The exact JSON structures and field constraints are not yet frozen.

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

The exact response fields and status lifecycle must be finalized in `sync-protocol.md`.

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
7. Agricultural entity relationship validation.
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
| Agricultural field schemas | Final types, requiredness, nullability and validation constraints |
| Error status mapping | Exact HTTP statuses and error codes |
| Error details | Final structure of the `details` field |
| Authentication and authorization | Access-control approach, role permissions and protected endpoints |
| Synchronization requests | Full-record and change-log batch request schemas |
| Synchronization responses | Processing result and receipt schemas |
| Operation lifecycle | Exact operation status definitions |
| Idempotency | Scope, retention and conflict behavior |
| Batch handling | Batch size and partial acceptance rules |
| Operation status retrieval | Exact status and receipt response structure |
| List endpoints | Filtering and pagination requirements, if justified |
| Administrative operations | Whether separate controlled write interfaces are required for research setup or test fixtures |

These decisions must be reflected in the relevant API and synchronization documentation before dependent implementation begins.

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

---

## 13. Document Status

This document establishes the API conventions, planned initial endpoint inventory and field-officer resource write boundaries.

The canonical API prefix, identifier formats, timestamp standard, read-only resource access and local-first mutation principle are established.

Exact request and response schemas, detailed error mappings, synchronization receipt structures and access-control implementation details remain subject to final specification and approval.

**Implementation status:** Not implemented.

**Related documents:**

- `requirements.md`
- `architecture.md`
- `sync-protocol.md`
- `test-plan.md`
- `SECURITY.md`

---

**OfflineLink Zambia — API Contract Specification**

*A shared interface agreement for consistent frontend, backend and synchronization development.*