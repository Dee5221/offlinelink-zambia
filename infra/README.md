# Infrastructure — OfflineLink Zambia

**Status:** Planned infrastructure workspace; implementation not started.

## Responsibilities

This directory is reserved for reproducible local infrastructure configuration, including PostgreSQL development services and controlled research network setup.

## Safety and reproducibility rules

- Never commit secrets.
- Keep local credentials in ignored `.env`.
- Document exposed ports and service dependencies.
- Use named Docker resources and explicit cleanup procedures if Docker is introduced.
- Network namespace and `tc/netem` scripts must identify their target interfaces and include safe teardown.
- Do not apply impairment or cleanup commands to the host's primary network interface.
- Record infrastructure versions and configuration for each experimental trial.

No container or network-emulation configuration is claimed to exist until it is implemented and tested.
