# OfflineLink Zambia — Stage 0 Foundation Documentation

**Project:** OfflineLink Zambia  
**Research title:** Design and Experimental Evaluation of an Offline-First Agricultural Data Collection Application for Unstable and Low-Bandwidth Network Conditions in Zambia  
**Document status:** Foundation baseline — updated  
**Version:** 0.4  
**Last updated:** 26 December 2026

---

## 1. Purpose

Stage 0 establishes the research, requirements, architectural and technical foundation for OfflineLink Zambia before application implementation proceeds.

Its purpose is to ensure that the project has a clearly defined research scope, approved objectives, documented system requirements, consistent architectural direction, and coordinated API, data-model and synchronization specifications.

The documents in this directory serve as the shared reference for subsequent development, testing and experimental evaluation.

They guide implementation; they do not, by themselves, demonstrate that application functionality has been implemented or tested.

## 2. Stage 0 Objectives

The foundation stage is intended to:

1. Establish the approved research objectives, questions and project scope.
2. Define the functional and non-functional system requirements.
3. Establish the intended system architecture and component responsibilities.
4. Define the agricultural data model and validation rules.
5. Define the API conventions and endpoint inventory.
6. Establish the synchronization correctness model for full-record and change-log approaches.
7. Define the testing and experimental verification strategy.
8. Identify unresolved technical decisions that must be finalized before dependent implementation begins.
9. Establish a controlled documentation and decision-making process.

## 3. Documentation Structure

The following documents constitute the Stage 0 foundation.

| Document | Responsibility |
|---|---|
| `requirements.md` | Approved research objectives, research questions, scope, functional requirements, non-functional requirements and evaluation definitions |
| `architecture.md` | Planned system components, architectural boundaries, technology direction and data flows |
| `data-dictionary.md` | Approved agricultural entities, field types, requiredness, nullability, constraints and relationships |
| `api-contract.md` | API conventions, endpoint inventory, agricultural entity API representation, error handling and synchronization interface requirements |
| `sync-protocol.md` | Full-record and change-log synchronization semantics, operation identity, retry handling, receipts and verification |
| `test-plan.md` | Testing levels, correctness scenarios, measurement validation and acceptance gates |
| `decisions/` | Records of approved, proposed, superseded or rejected technical and architectural decisions |

The root `README.md` provides the general project overview and links to the principal documentation.

## 4. Approval and Decision Status

Documentation decisions must be distinguished according to their current review status.

### 4.1 Approved baseline

The following research and design foundations have been approved:

- Research title, objectives and research questions.
- Project scope and principal system boundaries.
- Farmer, Farm, Crop and Observation as the agricultural data entities.
- The agricultural data dictionary, including field definitions, UUIDv4 identifiers, timestamp conventions, relationships, requiredness, nullability and stated validation constraints.
- Offline-first application direction.
- React and TypeScript frontend direction.
- IndexedDB for local client persistence.
- Python and FastAPI backend direction.
- PostgreSQL as the central database.
- Full-record and change-log synchronization as the two evaluation approaches.
- Shared correctness and experimental fairness requirements.
- Requirements traceability and evidence-based testing approach.
- API contract conventions, including the `/api/v1` prefix, UUIDv4 identifiers, UTC timestamps, structured error envelope and read-only agricultural resource endpoints for the field-officer workflow.
- The local-first mutation boundary: field-officer record changes are submitted through synchronization endpoints rather than ordinary resource write endpoints.
- ADR-0001, recorded as an accepted architectural decision.

### 4.2 Specified baseline with implementation-critical details still open

The following implementation-specific details or experimental parameters still require specification, verification or freeze before the dependent implementation or main experiments:

- Exact full-record and change-log request and response schemas and detailed receipt fields.
- Final HTTP status-code mapping and detailed error response structure.
- Authentication and authorization implementation details.
- Exact operation sequence representation.
- Batch-size selection and any pilot-dependent batch configuration.
- Final network traffic capture boundaries and measurement procedure.
- Final database migration and testing tool selections, where not already fixed by the architecture.
- Pilot verification and freeze of main-trial parameters.

The synchronization protocol document now records the accepted operation snapshot/change-entry semantics, operation identity and idempotency rules, atomic processing requirement, retry classes and limits, receipt outcomes, partial-batch acceptance and verified-completion criteria. Remaining implementation details and measurement parameters are identified separately. Its existence must not be interpreted as evidence that synchronization has been implemented or that all experimental parameters have been frozen.

The agricultural entity field definitions, types, requiredness, nullability, maximum lengths and relationships are not pending: they are defined in the approved `data-dictionary.md`. The core synchronization semantics listed above are also approved in ADR-0001 and `sync-protocol.md`; only their detailed wire schemas and implementation mappings remain open.

Approval of a general design direction does not automatically certify implementation or successful testing.

## 5. Documentation Authority

The foundation documents have different responsibilities:

- `requirements.md` is the authority for approved research objectives, scope and system requirements.
- `architecture.md` is the authority for planned system structure and component responsibilities.
- `data-dictionary.md` is the authority for agricultural entity fields, types, requiredness, nullability, constraints and relationships.
- `api-contract.md` is the shared reference for frontend/backend API compatibility, endpoint conventions and resource access boundaries.
- `sync-protocol.md` is the authority for synchronization semantics and research-critical correctness rules.
- `test-plan.md` defines how requirements and experimental behavior will be validated.
- Decision records document material decisions and changes affecting the other documents.

Where documents overlap, their respective responsibilities must be respected. A change to one document must be checked against the other affected documents to prevent inconsistencies.

In particular, the API contract must follow the data dictionary for agricultural entity definitions, and synchronization endpoint schemas must remain consistent with the synchronization protocol.

## 6. Implementation Readiness

Stage 0 documentation is a prerequisite for implementation, not an implementation deliverable.

The repository contains project documentation and decision records. The presence of these materials must not be interpreted as evidence that application functionality, database migrations, synchronization processing or research tooling has been implemented.

Before implementation begins, the relevant contracts must be sufficiently specified and approved for the layer being developed.

In particular:

- Backend implementation must follow the approved requirements, architecture, data dictionary and API contract.
- Frontend implementation must follow the same API contract and documented local persistence requirements.
- Synchronization implementation must follow the approved protocol baseline and its finalized implementation-critical parameters.
- Research tooling must follow the approved workload, measurement and verification definitions.
- Tests must provide evidence that implemented behavior satisfies the requirements.

Implementation status and test results must be reported from actual repository and execution evidence, not inferred from documentation approval.

## 7. Development Responsibilities

The planned development workflow uses separate responsibilities:

- **Qwen:** Backend implementation.
- **DeepSeek:** Frontend implementation.
- **ChatGPT:** Architecture coordination, prompt preparation, documentation review, integration oversight and validation support.

All implementation work must use the same approved documentation versions.

Generated code must be reviewed against the repository and relevant acceptance criteria. AI-generated output is not automatically accepted as correct or complete.

## 8. Change Control

The following are research-critical elements and must not be changed without explicit review:

- Research objectives and questions.
- Project scope.
- Agricultural data-model semantics.
- Synchronization semantics.
- Experimental metrics and definitions.
- Fairness requirements between synchronization approaches.
- Final-state correctness criteria.

Technical clarifications may be made when necessary, but they must be reflected in the relevant documentation.

Material decisions must be recorded in `decisions/` using the established Architecture Decision Record format.

Changes to the agricultural data model must be reflected in `data-dictionary.md` and all affected API, architecture, synchronization and test documents.

## 9. Stage 0 Completion Criteria

Stage 0 will be considered complete when:

1. The foundation documents have been reviewed and are mutually consistent.
2. Approved research objectives and requirements are clearly identified.
3. The agricultural data dictionary is approved and referenced consistently.
4. The architecture and component boundaries are sufficiently defined.
5. The API contract is sufficiently specified for the initial implementation layer.
6. The synchronization protocol's research-critical rules and implementation-critical parameters are finalized before synchronization implementation.
7. The remaining API, access-control and measurement decisions required for the initial implementation and experimental procedure are resolved.
8. The test plan provides traceable validation and acceptance criteria.
9. Relevant architectural and technical decisions are recorded.
10. The project owner has explicitly approved the foundation for the next development stage.

## 10. Next Stage

Following Stage 0 approval, the project will proceed to the foundation implementation stage.

That stage will establish and verify the development environment, application configuration, database and migration workflow, backend foundation, frontend foundation and basic verification procedures.

Implementation will proceed incrementally, with each layer tested before dependent components are introduced.

The implementation stage must begin with environment and repository inspection. Existing files and configuration must be verified before creating or replacing project structure.

---

**OfflineLink Zambia — Stage 0 Foundation**

*The purpose of this stage is to establish a consistent, research-aligned foundation before application development proceeds.*
