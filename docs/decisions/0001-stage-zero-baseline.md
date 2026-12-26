ADR-0001: Stage 0 Research and Architecture Baseline
- Status: Accepted
- Revision: 0.2
- Date: 2026-12-26
- Decision owners: Project owner and research team
- Decision scope: Research direction, system architecture, technology direction, synchronization principles, and documentation governance
1. Context
OfflineLink Zambia investigates offline-first agricultural data collection under unstable and low-bandwidth network conditions in Zambia.

The approved research title is:

Design and Experimental Evaluation of an Offline-First Agricultural Data Collection Application for Unstable and Low-Bandwidth Network Conditions in Zambia

The application will enable agricultural field officers to capture and manage farmer, farm, crop, and observation records without continuous internet connectivity.

The research compares full-record synchronization and change-log synchronization under controlled network conditions and equivalent workloads. The primary evaluation metrics are communication overhead, verified synchronization time, completion rate, and data consistency.

This ADR consolidates the project-owner-approved research, architecture, API, data dictionary, and synchronization design decisions. It establishes the intended system baseline; it does not imply that source code has been implemented or experimentally validated.
2. Decision
The project adopts the following Stage 0 baseline.
2.1 Research baseline
The approved research objectives and questions in docs/requirements.md are authoritative.

The application focuses on four entities: Farmer, Farm, Crop, and Observation. It supports field officers and a research operator. Experimental data will be synthetic; real farmer personally identifiable information is outside scope.

The approved objectives are:
1. Design and develop an offline-first agricultural data collection application enabling field officers to capture, view and update farmer and crop records without continuous internet connectivity and retain changes locally until synchronization is possible.
2. Implement full-record and change-log synchronization mechanisms to transfer locally stored agricultural data to a central server with consistent retry, duplicate-prevention and data-correctness rules.
3. Experimentally evaluate and compare the mechanisms under controlled emulated low-bandwidth and intermittent network conditions using communication overhead, verified synchronization time, completion rate and data consistency.
2.2 Architectural baseline
The system uses a client-server architecture with an offline-first web application.
Component	Selected technology
Frontend	React with TypeScript
Offline persistence	IndexedDB
Backend	Python with FastAPI
Central database	PostgreSQL
Network experimentation	Linux network namespaces, tc and netem
Version control	Git and GitHub
The frontend provides the field-officer interface and preserves local changes when connectivity is unavailable. IndexedDB stores records and pending logical operations. FastAPI validates and processes synchronization operations. PostgreSQL stores authoritative synchronized records. Research tooling generates workloads, executes experiments, collects measurements, analyses results, and exports evidence.
2.3 Data model baseline
Entity	Primary identifier	Parent relationship
Farmer	farmer_id	None
Farm	farm_id	farmer_id
Crop	crop_id	farm_id
Observation	observation_id	crop_id
Identifiers use client-generated UUIDv4 values. The approved docs/data-dictionary.md defines field-level requirements, types, nullability, validation and relationships.

The design includes required farmer first and last names; farm ownership through a farmer identifier; crop association through a farm identifier; observation association through a crop identifier; nullable crop planting dates and observation notes; free-text district and season fields; and UTC ISO 8601 timestamps.

Logical record creation and modification timestamps remain distinguishable from server processing timestamps. Server receipt time must not silently replace an offline record's logical modification time.
2.4 API baseline
The canonical API prefix is /api/v1, and the canonical health endpoint is /api/v1/health.

The API uses client-generated UUIDv4 identifiers, UTC ISO 8601 timestamps, structured errors, explicit validation and relationship checks, separate synchronization endpoints, processing receipts, and operation-status retrieval.

Field-officer mutations must follow the local-first synchronization workflow. Ordinary agricultural resource endpoints are read-only within the field-officer API. Field-officer record creation and modification must not bypass local persistence through direct resource POST, PATCH or DELETE operations.

The principal synchronization paths are:
- /api/v1/sync/full-record
- /api/v1/sync/change-log
- /api/v1/sync/operations/{operation_id}
Research and administrative write operations remain distinct from the normal field-officer workflow. The detailed contract is in docs/api-contract.md.
2.5 Synchronization baseline
Both mechanisms use the same logical workload, stable operation identifiers across attempts, equivalent logical ordering, the same retry policy, duplicate-prevention rules, processing receipts, final-state verification, and comparable measurement boundaries.

Full-record synchronization: Each logical edit preserves its own full-record snapshot when the operation is created. Snapshots belonging to different logical operations must not be silently coalesced or replaced.

Change-log synchronization: Each logical operation generates one corresponding change-log entry, preserving sufficient information to reproduce the intended final server state.

Operation identity and idempotency:
- Operation identifiers use UUIDv4 and remain unchanged across retries.
- The same operation ID with an equivalent payload returns the existing outcome without reapplying the operation.
- The same operation ID with a different payload is rejected.
- Operation processing and its receipt are persisted atomically.
- Operation identity remains available throughout the research evidence-retention period.
Retry policy: Five total attempts are permitted. For transient failures, exponential backoff delays are 1, 2, 4 and 8 seconds. Validation, relationship and idempotency conflicts are non-retryable. Exhausted operations remain available for inspection and are marked failed rather than silently discarded. If a response is lost after server processing, the client retries with the same operation ID and the server returns the existing outcome.

Receipts and batches: Receipt outcomes are processed, duplicate, and rejected. Batch processing returns an individual result for each logical operation and permits partial acceptance. Batch size will be determined during pilot testing.

Verification: Synchronization is verified complete only when all scheduled logical operations have processing evidence, no unresolved pending operations remain, the final central database state matches the deterministic expected state, and data consistency checks pass.

The detailed protocol is in docs/sync-protocol.md.
2.6 Experimental fairness baseline
The two mechanisms use equivalent starting datasets, logical edits, operation ordering, retry policies, backend and database conditions, comparable network profiles, consistent measurement procedures, and deterministic expected final states.

The study investigates the effect of edit distribution, including many distinct records versus repeated edits to fewer records.

The primary metrics are communication overhead, verified synchronization time, synchronization completion rate, and data consistency. Network emulation uses Linux network namespaces and traffic-control facilities, including tc and netem.

No performance advantage or experimental result will be assumed before experiments are executed and analysed.
3. Documentation baseline
The repository documentation is the shared source of truth.
Document	Responsibility
README.md	Project overview and navigation
docs/README-stage0.md	Stage 0 status and governance
docs/requirements.md	Research requirements and scope
docs/architecture.md	Planned system architecture
docs/data-dictionary.md	Data entities, fields and constraints
docs/api-contract.md	API endpoints, schemas and behaviour
docs/sync-protocol.md	Synchronization protocol
docs/test-plan.md	Verification and experimental test plan
docs/decisions/	Architecture decision records
Documentation must distinguish owner-approved decisions, proposals awaiting approval, unresolved parameters, implemented functionality, and tested and verified functionality. Approval of a design document does not prove implementation or testing.
4. Implementation and collaboration approach
Implementation proceeds in controlled stages after relevant documentation and interface contracts have been reviewed.

Planned AI-assisted responsibilities:
- Qwen: Backend implementation support.
- DeepSeek: Frontend implementation support.
- ChatGPT: Architecture coordination, technical review, prompt preparation, integration guidance, and documentation consistency.
These are intended responsibilities, not evidence of completed implementation. Generated code must be reviewed, integrated, and tested against approved requirements and acceptance criteria. GitHub is the central version-control and project-documentation repository.

Material changes to approved architecture, data structures, synchronization behaviour, or research methodology must be reviewed and documented.
5. Consequences
5.1 Positive consequences
- Establishes a common research and technical direction.
- Reduces inconsistencies between implementation and dissertation documentation.
- Provides a shared technical baseline for AI-assisted development.
- Makes synchronization comparisons more reproducible.
- Separates field-officer operations from research administration.
- Establishes operation identity and duplicate-prevention principles.
- Supports traceability between requirements, tests, and experimental results.
- Separates approved design from implementation progress.
5.2 Constraints and trade-offs
- IndexedDB introduces browser-side persistence and transaction-management considerations.
- Offline-first operation requires careful queue management and recovery handling.
- Both synchronization mechanisms require equivalent workloads and reliable verification.
- FastAPI and PostgreSQL introduce backend deployment and integration responsibilities.
- Network emulation must be configured consistently.
- Receipts and idempotency require deliberate persistence and retention policies.
- Batch processing must account for individual outcomes and partial acceptance.
6. Outstanding decisions and parameters
The following remain subject to implementation planning, pilot testing, or further project-owner approval:
1. Final batch size and batch-size limits.
2. Exact network measurement boundaries and traffic-capture procedures.
3. Experimental workload sizes, repetitions, and network profiles.
4. Detailed authentication and access-control implementation.
5. Final deployment configuration and operational environment.
6. Any additional implementation-level conflict handling required by the approved single-user experimental scope.
These matters must be resolved before the relevant implementation or experimental stage depends on them. They do not invalidate the approved research direction or synchronization rules.
7. Review and change control
This ADR is the authoritative decision record for the agreed Stage 0 research direction, architectural choices, technology direction, and governance approach.

Material changes must be documented and justified. Where a change affects an accepted decision, a new ADR should be created rather than silently rewriting the historical decision.

The project owner must approve material changes affecting research objectives or scope, core architecture or technology direction, the data model and relationships, synchronization semantics, or experimental fairness and evaluation methodology.
8. Acceptance
Decision: Accepted

The project owner has approved this Stage 0 research and architecture baseline.

The accepted baseline confirms that the research direction, architectural and technology direction, four-entity data model, local-first API and synchronization principles, retry/idempotency/receipt rules, experimental fairness principles, and documentation governance are accepted.

It also explicitly distinguishes approved design, unresolved parameters, and implemented functionality.

Implementation status: This record establishes the accepted design direction. It does not certify that application source code, integration, automated tests, or experimental results have been completed.