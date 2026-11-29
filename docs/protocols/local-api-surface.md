# Local kOS Connect API Surface

**Status:** Draft application contract, version 0.1.0. These routes are proposed local-service interfaces, not implemented endpoints or a stable public API.

All requests are exchanged only after authenticated transport establishment. The server MUST bind the authenticated peer identity to the device record and authorize every operation against the current trust state and capability grants. A client-supplied `device_id` is never sufficient authentication.

## Device and pairing

| Method | Path | Purpose | Required authorization |
|---|---|---|---|
| GET | `/v1/device/info` | Return public local device metadata | Authenticated session |
| POST | `/v1/pair/requests` | Submit a short-lived pairing request | Pairing bootstrap context |
| POST | `/v1/pair/requests/{request_id}/decision` | Record receiver-side approve/deny decision | Local user approval on receiving device |
| GET | `/v1/devices` | List trusted devices and granted capabilities | Local user session |
| POST | `/v1/devices/{device_id}/revoke` | Revoke a trusted device | Local user confirmation |

## Synchronization

| Method | Path | Purpose | Required authorization |
|---|---|---|---|
| GET | `/v1/sync/manifest` | Read supported change metadata | Active device + category grants |
| GET | `/v1/sync/changes` | Fetch changes after a cursor | Active device + category grants |
| POST | `/v1/sync/changes` | Submit bounded change batches | Active device + category grants |
| POST | `/v1/files/transfers` | Initiate a resumable file transfer | `file_transfer` grant |

## Common behavior

- Prefix all routes with `/v1`; major-version changes require a new route prefix.
- JSON payloads declare their schema version and validate against the kOS-Core schemas.
- Reject unknown mandatory fields, unsupported major versions, oversized bodies, invalid cursors, and malformed identifiers.
- Use request IDs/idempotency keys for retryable mutations.
- Return structured errors: `400` invalid request, `401` unauthenticated, `403` not authorized/revoked, `404` unknown resource, `409` conflict or replay, `413` payload too large, `415` unsupported media type, `429` rate limited, `503` temporarily unavailable.
- Do not return private keys, reusable secrets, local filesystem paths, or internal storage details.
- Revocation must take effect before the next privileged operation and terminate active sessions where feasible.

## Open contract decisions

Request/response envelopes, cursor semantics, change conflict representation, chunk upload framing, protocol negotiation, and precise error bodies still need schemas and interoperability fixtures. Do not implement a production daemon based on this draft alone.
