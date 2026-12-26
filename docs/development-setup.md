# OfflineLink Zambia — Development Environment Setup

**Status:** Initial development baseline  
**Version:** 0.1  
**Host:** Linux Mint (Ubuntu-based)

## 1. Purpose

This guide establishes a reproducible local development environment for the approved stack. It does not claim that application services have been implemented.

## 2. Prerequisites

Install and verify:

- Git
- Python 3.11 or newer compatible with the selected FastAPI dependency set
- Node.js LTS and npm
- PostgreSQL
- A modern Chromium-based browser
- Python virtual environment support

Record exact versions in the project environment record before implementation begins. Do not assume the newest major versions are compatible without checking package support.

## 3. Clone the repository

```bash
git clone https://github.com/Dee5221/offlinelink-zambia.git
cd offlinelink-zambia
```

## 4. Environment configuration

```bash
cp .env.example .env
```

Edit `.env` with local PostgreSQL credentials. The `.env` file is ignored by Git. Never commit secrets or use production credentials for development.

## 5. Backend environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Backend dependencies and commands will be added to `backend/pyproject.toml` when the initial backend implementation is established. Do not install ad-hoc packages globally.

## 6. Frontend environment

Install Node.js LTS, then verify:

```bash
node --version
npm --version
```

The frontend package manifest and scripts will be established in `frontend/` as part of the frontend foundation. Keep dependencies local to that package.

## 7. PostgreSQL

Create a local development database and role using the values in `.env.example`, or adapt the environment values to an existing local PostgreSQL installation.

Do not commit database passwords. Database schema changes must be delivered through versioned migrations; do not rely on manually edited production-like schemas.

## 8. Network emulation

The research environment will use Linux network namespaces and `tc/netem`. These commands generally require elevated privileges. Network emulation scripts must be explicit about interfaces, namespaces and cleanup. Never run destructive network commands against the host's primary network interface.

The exact profiles and capture boundaries will be documented and frozen during pilot preparation.

## 9. Verification

Before development work begins, record successful version checks and confirm:

- Git repository is clean and current.
- Python virtual environment activates.
- Node and npm execute.
- PostgreSQL service is available.
- Local environment file is not tracked by Git.

Application tests are not yet available and must not be reported as passing until implemented and run.

## 10. Source-of-truth documents

Implementation must follow:

- `requirements.md`
- `architecture.md`
- `data-dictionary.md`
- `api-contract.md`
- `sync-protocol.md`
- `test-plan.md`
- Accepted ADRs under `decisions/`
