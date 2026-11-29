# kOS Everywhere Architecture Overview

**Status:** Draft, pre-alpha  
**Last updated:** 2026-11-29

## 1. System map

kOS Everywhere consists of four independently developed operating-system products and shared ecosystem services.

| Product/service | Responsibility |
|---|---|
| kOS Desktop | Existing Kali Linux + KDE Plasma desktop distribution |
| kOS PhoneOS | Mobile OS product based on a supported AOSP target |
| kOS WatchOS | Wearable experience and supported wearable integrations |
| kOS ConsoleOS | Controller-first Linux gaming environment |
| kOS-Core | Platform-neutral specifications, schemas, and compatibility rules |
| kOS-Connect | Device discovery, pairing, local transport, and client-side sync |
| kOS-Design | Shared design tokens, theme definitions, and visual assets |
| kOS-Cloud | Optional remote synchronization and backup services |

Each OS repository owns its platform-specific build, UI, packaging, update, and recovery mechanisms. Shared repositories publish versioned contracts and components; they do not impose one UI toolkit or operating-system base on every platform.

## 2. Local-first and cloud-optional operation

Local pairing and supported device-to-device transfers MUST work without a cloud account or internet connection. Cloud synchronization is an optional service that users explicitly enable.

Local and cloud transports SHOULD implement the same logical sync contract so clients do not need separate data models for each transport.

## 3. Trust boundaries

- Device: one enrolled installation with a unique cryptographic identity.
- Pairing session: a temporary, user-approved process to establish trust.
- Local transport: a network path between trusted devices; discovery alone does not establish trust.
- Cloud service: an optional remote endpoint that authenticates devices and enforces authorization.
- Synced data category: an explicitly enabled class of user data with its own retention and conflict policy.

A device discovered on a local network MUST NOT be treated as trusted until pairing is confirmed by the user.

## 4. Pairing lifecycle

1. A device advertises availability using local discovery or presents a manual pairing option.
2. The initiating device requests pairing.
3. Both devices display a short-lived confirmation code or QR-based confirmation.
4. The user verifies and approves pairing on the device being added.
5. Devices establish an authenticated encrypted session and register each other's public identity.
6. Either device can revoke the relationship; revocation invalidates future sessions and sync authorization.

The exact cryptographic handshake and wire format require a dedicated reviewed protocol specification before production implementation. Implementations MUST use established cryptographic libraries and platform secure storage.

## 5. Synchronization model

Sync is based on versioned records and manifests rather than copying arbitrary system directories.

Initial candidate categories:

- Theme and accent preference.
- Wallpaper selection or explicitly selected wallpaper files.
- Notification preferences.
- Approved file transfers and transfer history.
- Supported game-save data, subject to per-game rules.
- Paired-device registry metadata.

The following MUST NOT be synchronized as ordinary settings:

- Passwords or authentication credentials.
- Private keys or recovery secrets.
- Access tokens, cookies, or session material.
- Arbitrary privileged system configuration.
- Unreviewed application databases or data whose license/privacy rules prohibit transfer.

## 6. Conflict handling

- Simple preferences: retain revisions and present a clear resolution when automatic resolution is unsafe.
- Files: preserve both versions when a safe merge is unavailable.
- Notifications: synchronize preferences, not historical notification replay.
- Game saves: require a game-specific policy; do not assume all saves are portable or mergeable.
- Device registry: changes require explicit trust and authorization checks.

No silent destructive overwrite is permitted where merge safety is unknown.

## 7. Security requirements

- Authenticated, encrypted transport for local and cloud sessions.
- Unique per-installation device identities.
- Explicit pairing approval and device revocation.
- Least-privilege access to each sync category.
- Integrity verification for transferred files and update artifacts.
- No secrets in logs, crash reports, or diagnostics.
- Cloud data encrypted in transit and at rest; end-to-end encryption is a target for private user content and must be specified before cloud launch.
- Rate limits and abuse protections for public cloud endpoints.

## 8. Compatibility and versioning

Every protocol and schema has an explicit version. Clients advertise supported protocol ranges and capabilities. A server or peer MUST reject an incompatible required protocol version with a structured error; it MUST NOT silently reinterpret messages.

Breaking changes require a new major schema/protocol version and a migration or compatibility plan.

## 9. Open design decisions

- Device identity key algorithms and rotation/recovery policy.
- Pairing handshake and exact local transport.
- Cloud account model and identity provider.
- End-to-end encryption key management and recovery.
- Per-category retention, quotas, and deletion semantics.
- Supported hardware and platform-specific secure-storage capabilities.
