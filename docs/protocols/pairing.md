# Device Pairing Protocol Requirements

**Status:** Requirements draft; not a finalized wire protocol.

## Goals

- Pair devices over a local network without requiring cloud access.
- Require explicit user approval on the device being enrolled.
- Establish a durable device identity and authenticated sessions.
- Support revocation and re-pairing.
- Avoid trusting unauthenticated discovery messages.

## Required behavior

1. Discovery MUST be treated as an untrusted hint only.
2. Pairing requests MUST expire after a short, documented interval.
3. The receiving device MUST display the identity and requested permissions before approval.
4. Approval MUST be an explicit user action on the receiving device.
5. Confirmation SHOULD use a QR code or short authentication string verified on both devices.
6. Session establishment MUST use a reviewed, standard authenticated key-exchange protocol and established cryptographic libraries.
7. Private keys MUST be generated and stored using platform-appropriate secure facilities where available.
8. The device relationship MUST be visible and revocable in device settings.
9. Revocation MUST prevent new sessions and invalidate authorization for future sync operations.
10. Pairing and security logs MUST NOT contain private keys, tokens, or reusable secrets.

## Discovery

mDNS/DNS-SD is a proposed local discovery mechanism. Implementations MUST provide a manual address or QR fallback because multicast discovery may be unavailable on guest networks, segmented Wi-Fi, or restricted platforms.

Discovery records MUST NOT contain secrets or be interpreted as proof of identity.

## Permissions

Pairing and data-category authorization are separate decisions. A user may trust a device while enabling only selected sync categories. Permission changes MUST take effect on subsequent operations and be reflected in the device UI.

## Not yet specified

This document does not define a cryptographic wire format, cipher suite, QR payload, or production endpoint. Those require a dedicated security review and interoperability test vectors before implementation.
