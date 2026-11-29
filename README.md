# kOS-Core

Shared, platform-neutral contracts and specifications for the kOS Everywhere ecosystem.

This repository is the source of truth for interoperable data models, protocol specifications, compatibility rules, and architecture decisions used by kOS Desktop, PhoneOS, WatchOS, ConsoleOS, Connect, and Cloud.

## Scope

- Device identity and trust model specifications.
- Pairing and local-discovery requirements.
- Synchronization manifests, change records, and conflict semantics.
- Versioned JSON schemas and compatibility guidance.
- Shared security and privacy requirements.

## Non-goals

- Platform-specific user interfaces or system integrations.
- A production cloud server or storage implementation.
- Replacing native secure-storage, networking, or cryptographic libraries.
- Synchronizing passwords, private keys, access tokens, or arbitrary privileged system configuration.

## Ecosystem repositories

- [kOS Desktop](https://github.com/KaiDevious/kOS)
- [kOS-PhoneOS](https://github.com/KaiDevious/kOS-PhoneOS)
- [kOS-WatchOS](https://github.com/KaiDevious/kOS-WatchOS)
- [kOS-ConsoleOS](https://github.com/KaiDevious/kOS-ConsoleOS)
- [kOS-Connect](https://github.com/KaiDevious/kOS-Connect)
- [kOS-Design](https://github.com/KaiDevious/kOS-Design)
- [kOS-Cloud](https://github.com/KaiDevious/kOS-Cloud)

## Status

**Pre-alpha / specification phase.** These documents define initial design direction, not a claim that a production protocol or service is implemented. Proposed endpoints and schemas may change before a stable 1.0 release.

## Repository map

- docs/architecture — ecosystem architecture and trust boundaries.
- docs/protocols — pairing and synchronization requirements.
- docs/decisions — architecture decision records.
- schemas — versioned machine-readable JSON schemas.

## Design principles

1. Local-first: devices can pair and exchange supported data without cloud access.
2. Cloud-optional: remote sync is opt-in and not required for local operation.
3. Explicit consent: pairing, sync categories, and device revocation have clear user controls.
4. Least privilege: sync only supported user data; never treat system secrets as preferences.
5. Interoperability: native platform clients implement shared versioned contracts.
6. Secure by default: authenticated encrypted transport, protected key storage, integrity checks, and privacy-preserving diagnostics.

## License

Code and specifications are licensed under Apache License 2.0. See LICENSE. Third-party materials retain their own notices and licenses.


## Protocol contracts

The `schemas/` directory contains versioned device and sync contracts. Pairing payload schemas define request expiry, explicit receiver decisions, capability grants, and public trusted-device metadata. See [the pairing protocol](docs/protocols/pairing.md). These remain pre-alpha contracts and are not production endpoints.

- [Local Connect API surface draft](docs/protocols/local-api-surface.md)

- [kOS Everywhere phased roadmap](docs/roadmap.md)
