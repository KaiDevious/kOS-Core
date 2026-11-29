# ADR 0001: Local-first, cloud-optional ecosystem

- **Status:** Accepted as product direction
- **Date:** 2026-11-29

## Context

kOS Everywhere spans desktop, phone, wearable, and console products. Users need device-to-device functionality even when they have no account, no internet connection, or do not want remote storage.

## Decision

The ecosystem will support local device pairing and supported synchronization without a cloud account. Cloud sync and backup will be optional and explicitly enabled by the user. Local and cloud transports will share the same logical data contracts where practical.

## Consequences

- Local discovery and secure pairing are foundational requirements.
- Cloud availability cannot be a prerequisite for core local workflows.
- Clients need clear per-category sync controls.
- Cloud-specific authentication, storage, retention, and encryption are separate design concerns.
- Offline behavior and conflict resolution must be tested as first-class cases.
