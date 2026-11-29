# Synchronization Contract Requirements

**Status:** Requirements draft; not a finalized wire protocol.

## Principles

- Local-first and cloud-optional.
- Explicit opt-in per data category.
- Versioned, inspectable change records.
- Resumable transfers with integrity verification.
- Visible conflict handling; no unsafe silent overwrite.
- Same logical data contract for local and cloud transports.

## Proposed categories

| Category | Default | Conflict policy |
|---|---|---|
| Appearance preferences | Off until enabled | Revision-based; surface unresolved conflicts |
| Wallpaper preference | Off | Revision-based; transfer asset only when permitted |
| Notification preferences | Off | Per-setting merge where defined |
| User-selected files | Off | Preserve both versions if merge is unsafe |
| Game saves | Off | Per-game support and conflict policy required |
| Device registry | Local trust flow | Explicit approval and revocation |

## Change record requirements

A change record SHOULD include schema version, stable record identifier, data category, origin device identifier, revision metadata, timestamp, payload or content reference, and integrity metadata.

A record MUST NOT contain passwords, private keys, session tokens, or other authentication secrets.

## Transfer requirements

- Large transfers SHOULD be chunked and resumable.
- The receiver MUST verify content integrity before making a transferred file available.
- Interrupted transfers MUST be safely resumable or cleanly discarded.
- The receiver MUST enforce storage limits and category permissions.
- File paths and names MUST be normalized and checked to prevent traversal or unintended writes.

## Conflict behavior

When a safe merge is not defined, preserve both versions and ask the user to choose. The system MUST NOT silently destroy the only copy of user data.

## Proposed API surface

These are conceptual endpoint names only; no server implementation or stable public API is implied:

- GET /v1/device/info
- POST /v1/pair/request
- POST /v1/pair/confirm
- GET /v1/sync/manifest
- POST /v1/sync/changes
- GET /v1/sync/changes
- POST /v1/files/transfer
- POST /v1/device/revoke

Local and cloud transports may expose different network routes while implementing equivalent logical operations.

## Deletion and retention

Deletion semantics, tombstone lifetime, account deletion, backup retention, and device-offline behavior require explicit policy before cloud production launch.
