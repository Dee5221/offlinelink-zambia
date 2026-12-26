# OfflineLink Zambia — Data Dictionary

**Project:** OfflineLink Zambia  
**Research title:** Design and Experimental Evaluation of an Offline-First Agricultural Data Collection Application for Unstable and Low-Bandwidth Network Conditions in Zambia  
**Document type:** Data Dictionary and Domain Model Specification  
**Status:** Approved  
**Version:** 0.1  
**Date:** 13 November 2026

---

## 1. Purpose

This document defines the approved initial data model for OfflineLink Zambia. It establishes the four agricultural entities, their attributes, data types, requiredness, nullability, relationships and validation constraints.

The data dictionary is the shared reference for frontend types, IndexedDB records, backend validation, PostgreSQL schema design, synchronization payloads, synthetic workload generation and data-consistency tests.

The initial domain consists of:

1. Farmer
2. Farm
3. Crop
4. Observation

The model is intentionally limited to the research scope. It does not define marketplace, payment, financial, geolocation or AI-diagnosis data.

## 2. General Data Conventions

### 2.1 Identifiers

- Each entity uses a client-generated UUIDv4 identifier.
- Identifiers are created when the entity is first created locally.
- An identifier remains unchanged when the record is synchronized.
- Identifiers must be unique within their entity table.
- Parent identifiers must reference existing records of the correct entity type.

### 2.2 Timestamps

All entity records contain:

- `created_at`: logical time at which the record was created.
- `updated_at`: logical time of the latest modification represented by the record.

Timestamps use UTC ISO 8601 representation at API boundaries and timezone-aware timestamp storage in the database.

The logical timestamps associated with an offline record must be preserved through synchronization. Server receipt or processing timestamps are separate operational metadata and must not overwrite the client's logical `created_at` or `updated_at` values.

### 2.3 Text Fields

Text fields use the maximum lengths specified in the entity tables below. Values must be trimmed and must not exceed their defined maximum lengths.

District and season are free-text values in the initial research model. No controlled vocabulary is imposed.

### 2.4 Nullability and Requiredness

A required field must be supplied with a valid value. A nullable field may contain a null value where explicitly stated.

The initial model has two explicitly nullable domain fields:

- `Crop.planting_date`
- `Observation.notes`

Other listed domain attributes are required unless otherwise indicated.

### 2.5 Date Fields

Date-only values use the ISO 8601 calendar-date format, `YYYY-MM-DD`.

Date-only fields must not be silently interpreted as UTC timestamps.

## 3. Entity Definitions

### 3.1 Farmer

**Purpose:** Represents an individual farmer whose farm records are maintained by the application.

| Field | Data type | Required | Nullable | Constraint / description |
|---|---|---:|---:|---|
| `farmer_id` | UUID | Yes | No | Client-generated UUIDv4 primary key |
| `first_name` | VARCHAR(100) | Yes | No | Farmer's first name; maximum 100 characters |
| `last_name` | VARCHAR(100) | Yes | No | Farmer's last name; maximum 100 characters |
| `created_at` | TIMESTAMPTZ | Yes | No | Logical record creation timestamp in UTC |
| `updated_at` | TIMESTAMPTZ | Yes | No | Logical latest-modification timestamp in UTC |

**Validation rules:**

- `farmer_id` must be a valid UUIDv4.
- `first_name` and `last_name` must not be empty after trimming.
- Each name must not exceed 100 characters.
- `created_at` and `updated_at` must be valid timezone-aware timestamps.
- `updated_at` must not precede `created_at`.

**Relationships:**

- One Farmer may be associated with zero or more Farms.
- A Farm must reference one Farmer.

### 3.2 Farm

**Purpose:** Represents a farm associated with a farmer.

| Field | Data type | Required | Nullable | Constraint / description |
|---|---|---:|---:|---|
| `farm_id` | UUID | Yes | No | Client-generated UUIDv4 primary key |
| `farmer_id` | UUID | Yes | No | Foreign key referencing `Farmer.farmer_id` |
| `farm_name` | VARCHAR(150) | Yes | No | Farm name; maximum 150 characters |
| `district` | VARCHAR(100) | Yes | No | Free-text district; maximum 100 characters |
| `created_at` | TIMESTAMPTZ | Yes | No | Logical record creation timestamp in UTC |
| `updated_at` | TIMESTAMPTZ | Yes | No | Logical latest-modification timestamp in UTC |

**Validation rules:**

- `farm_id` and `farmer_id` must be valid UUIDv4 values.
- `farmer_id` must reference an existing Farmer.
- `farm_name` must not be empty after trimming and must not exceed 150 characters.
- `district` must not be empty after trimming and must not exceed 100 characters.
- District is free text; the initial model does not require a predefined district catalogue.
- `updated_at` must not precede `created_at`.

**Relationships:**

- Each Farm belongs to exactly one Farmer.
- One Farmer may have multiple Farms.
- One Farm may be associated with zero or more Crops.

### 3.3 Crop

**Purpose:** Represents a crop associated with a farm.

| Field | Data type | Required | Nullable | Constraint / description |
|---|---|---:|---:|---|
| `crop_id` | UUID | Yes | No | Client-generated UUIDv4 primary key |
| `farm_id` | UUID | Yes | No | Foreign key referencing `Farm.farm_id` |
| `crop_name` | VARCHAR(100) | Yes | No | Crop name; maximum 100 characters |
| `season` | VARCHAR(100) | Yes | No | Free-text season; maximum 100 characters |
| `planting_date` | DATE | No | Yes | Planting date; may be unknown or unavailable |
| `created_at` | TIMESTAMPTZ | Yes | No | Logical record creation timestamp in UTC |
| `updated_at` | TIMESTAMPTZ | Yes | No | Logical latest-modification timestamp in UTC |

**Validation rules:**

- `crop_id` and `farm_id` must be valid UUIDv4 values.
- `farm_id` must reference an existing Farm.
- `crop_name` must not be empty after trimming and must not exceed 100 characters.
- `season` must not be empty after trimming and must not exceed 100 characters.
- Season is free text; the initial model does not require a predefined season catalogue.
- `planting_date` may be null. If supplied, it must be a valid ISO 8601 calendar date.
- `updated_at` must not precede `created_at`.

**Relationships:**

- Each Crop belongs to exactly one Farm.
- One Farm may have multiple Crops.
- One Crop may be associated with zero or more Observations.

### 3.4 Observation

**Purpose:** Represents a field observation associated with a crop.

| Field | Data type | Required | Nullable | Constraint / description |
|---|---|---:|---:|---|
| `observation_id` | UUID | Yes | No | Client-generated UUIDv4 primary key |
| `crop_id` | UUID | Yes | No | Foreign key referencing `Crop.crop_id` |
| `observation_date` | DATE | Yes | No | Date on which the observation was made |
| `observation_type` | VARCHAR(100) | Yes | No | Observation category/type; maximum 100 characters |
| `notes` | VARCHAR(2000) | No | Yes | Optional observation notes; maximum 2,000 characters |
| `created_at` | TIMESTAMPTZ | Yes | No | Logical record creation timestamp in UTC |
| `updated_at` | TIMESTAMPTZ | Yes | No | Logical latest-modification timestamp in UTC |

**Validation rules:**

- `observation_id` and `crop_id` must be valid UUIDv4 values.
- `crop_id` must reference an existing Crop.
- `observation_date` must be a valid ISO 8601 calendar date.
- `observation_type` must not be empty after trimming and must not exceed 100 characters.
- `notes` may be null. If supplied, it must not exceed 2,000 characters.
- `updated_at` must not precede `created_at`.

**Relationships:**

- Each Observation belongs to exactly one Crop.
- One Crop may have multiple Observations.

## 4. Relationship Summary

The entity relationship structure is:

```text
Farmer (1) -------- (0..*) Farm
Farm   (1) -------- (0..*) Crop
Crop   (1) -------- (0..*) Observation
```

The corresponding foreign-key relationships are:

| Child entity | Foreign key | Parent entity | Referenced key |
|---|---|---|---|
| Farm | `farmer_id` | Farmer | `farmer_id` |
| Crop | `farm_id` | Farm | `farm_id` |
| Observation | `crop_id` | Crop | `crop_id` |

Foreign-key integrity must be enforced by the backend and central database. A child record must not be accepted as successfully persisted when its required parent record does not exist.

The initial research scope does not define cascading deletion. DELETE operations are outside the initial field-officer API scope.

## 5. Data Integrity Requirements

The following integrity rules apply across the four entities:

1. Primary identifiers must be valid UUIDv4 values and unique.
2. Foreign keys must reference the correct parent entity.
3. Required fields must not be null or blank.
4. Text fields must respect their defined maximum lengths.
5. Nullable fields may be absent or null only where explicitly allowed.
6. Date-only values must be valid calendar dates.
7. Timestamps must be timezone-aware and represented in UTC at API boundaries.
8. A record's logical timestamps must be preserved during synchronization.
9. Invalid parent-child relationships must be rejected.
10. The final server state must be checked against the deterministic expected state after experimental synchronization.

## 6. Synchronization and Data Representation

The same domain entities and logical record values must be represented by both synchronization mechanisms.

### 6.1 Full-Record Synchronization

A full-record operation carries the complete record snapshot required by the approved synchronization protocol.

Each logical edit preserves its own snapshot at operation creation. Snapshots for separate logical operations must not be silently replaced or coalesced.

### 6.2 Change-Log Synchronization

A change-log operation carries the change information required to reproduce the logical edit at the server.

Each logical operation produces one corresponding change-log entry.

### 6.3 Identity and Timestamps

Entity IDs remain stable across local storage and synchronization. Operation IDs are separate from entity IDs and identify logical synchronization operations.

The entity's logical `created_at` and `updated_at` values must not be replaced by server processing time. Any server receipt or processing timestamp belongs to synchronization metadata, not to the entity's logical timestamp fields.

### 6.4 Data Correctness

Both mechanisms must produce the same expected final domain state when supplied with the same logical workload.

Data consistency verification must check:

- Presence of expected records.
- Correct entity identifiers.
- Correct field values.
- Correct parent-child relationships.
- Preservation of logical timestamps.
- Absence of unintended duplicate records.
- Absence of missing or incorrectly applied logical operations.

## 7. Synthetic Research Data

All experimental datasets must use synthetic records.

Synthetic data must:

- Follow the field and relationship constraints in this document.
- Use valid UUIDv4 identifiers.
- Include valid parent-child relationships.
- Include both populated and permitted nullable fields.
- Support reproducible workload generation.
- Avoid real farmer personal information.

The research tooling must be able to generate deterministic datasets and expected final states so that the two synchronization mechanisms can be evaluated against equivalent inputs.

The dataset generator must not introduce invalid records unless a specific negative validation test intentionally requires them.

## 8. Implementation Mapping

This data dictionary is the shared domain reference for:

- Frontend TypeScript interfaces and validation.
- IndexedDB object stores and local record representation.
- Backend request and response schemas.
- PostgreSQL tables, primary keys and foreign keys.
- Synchronization payload definitions.
- Synthetic workload generation.
- Data validation and consistency tests.

Implementation-specific names may differ internally only where the mapping to this approved domain model remains explicit and consistent.

Any change to entity fields, types, requiredness, nullability, length constraints or relationships must be reviewed and reflected in this document and affected API, architecture, synchronization and test documentation.

## 9. Approval

**Decision: Approved**

This data dictionary establishes the approved initial agricultural domain model for OfflineLink Zambia.

The four entities, their relationships, UUIDv4 identifier convention, timestamp approach, nullable fields, free-text season and district fields, and stated maximum text lengths form the baseline for implementation.

**Implementation status:** This document specifies the approved data model. It does not certify that database migrations, backend schemas, frontend models or data validation tests have been implemented or passed.
