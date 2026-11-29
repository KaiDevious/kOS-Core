# kOS Everywhere Roadmap

**Status:** Working roadmap, pre-alpha. Repository foundations are in draft pull requests; no new platform release is implied.

## Repository map

| Repository | Responsibility |
|---|---|
| [kOS](https://github.com/KaiDevious/kOS) | Existing Kali Linux + KDE desktop product |
| [kOS-Core](https://github.com/KaiDevious/kOS-Core) | Shared schemas, protocol contracts, architecture decisions |
| [kOS-Connect](https://github.com/KaiDevious/kOS-Connect) | Local discovery, pairing, transfers, sync clients |
| [kOS-Design](https://github.com/KaiDevious/kOS-Design) | Canonical themes, semantic tokens, shared visual assets |
| [kOS-Cloud](https://github.com/KaiDevious/kOS-Cloud) | Optional cloud sync and encrypted backup service |
| [kOS-PhoneOS](https://github.com/KaiDevious/kOS-PhoneOS) | AOSP-based mobile platform direction |
| [kOS-WatchOS](https://github.com/KaiDevious/kOS-WatchOS) | Wearable platform direction |
| [kOS-ConsoleOS](https://github.com/KaiDevious/kOS-ConsoleOS) | Controller-first Linux gaming platform |

## Phase 0 — Foundations

- Preserve the existing kOS Desktop identity and CLI compatibility.
- Define shared device, pairing, sync, cloud-object, and theme contracts.
- Establish threat models, contribution rules, licensing boundaries, and CI validation.
- Keep cloud optional and local sync independent of accounts/internet.
- Keep all new work on reviewed feature branches.

**Exit criteria:** Draft PRs reviewed; schema validation passes; open protocol decisions recorded.

## Phase 1 — Local pairing and interoperability

- Select and review the cross-platform authenticated transport/bootstrap design.
- Define exact transcript binding, identity fingerprints, QR/SAS verification, and replay rules.
- Publish interoperability test vectors and negative/security test cases.
- Implement platform-backed device identity and durable revocation.
- Implement local discovery with manual fallback.
- Validate capability authorization before each sync operation.

**Exit criteria:** Independent security review; two different implementations can pair, revoke, and reject replay/expired requests over a local network without cloud access.

## Phase 2 — Desktop integration

- Fix Control Center metadata and maintain signed APT update behavior.
- Add a Devices page only when the underlying pairing service is functional.
- Add per-device and per-category permissions, revocation, and offline status.
- Integrate local transfers and appearance preference sync.
- Preserve existing CLI command behavior and document any new commands.

**Exit criteria:** Tested Desktop-to-Desktop pairing, revocation, offline transfer, and recovery.

## Phase 3 — Platform clients

- Select a reference phone, watch, and console/PC target.
- Build against upstream platform bases before applying kOS changes.
- Implement native adapters for Core schemas and Connect transport.
- Validate updates, recovery, power, accessibility, and device-specific functionality.
- Publish exact hardware support matrices; do not claim universal compatibility.

**Exit criteria:** Each platform has a reproducible engineering build on at least one named reference target and a documented recovery path.

## Phase 4 — Optional cloud

- Finalize encryption/key lifecycle design and recovery tradeoffs.
- Implement account/device authorization and category-level access control.
- Implement bounded, resumable ciphertext object storage and integrity checks.
- Implement export, deletion, retention, backup expiry, and restore safety.
- Validate that local sync remains functional when cloud is disabled or unavailable.

**Exit criteria:** Independent security/privacy review, verified deletion/restore behavior, tested client-side encryption, and clear opt-in UX.

## Release gates

No production release until:
- Security-sensitive protocol and update paths have independent review.
- Schema compatibility and interoperability tests pass.
- Revocation, deletion, recovery, and rollback are tested.
- Accessibility and reduced-transparency fallbacks are verified.
- Supported hardware, limitations, and known issues are published.
- Cloud encryption claims match the implementation exactly.
