# Security Policy

## Scope

This repository contains specifications and schemas for kOS Everywhere. Security issues may affect kOS Desktop, PhoneOS, WatchOS, ConsoleOS, Connect, and Cloud.

## Reporting a vulnerability

Do not publish exploitable details in a public issue. Use GitHub's private vulnerability reporting feature for this repository if enabled. If unavailable, contact the repository owner through a private GitHub channel. Include a concise description, affected specification or implementation, reproduction steps, potential impact, and suggested mitigation. Do not include passwords, private keys, tokens, or other secrets.

## Security design expectations

- Pairing requires explicit approval on the device being added.
- Device identities use unique keys protected by platform-appropriate secure storage.
- Network sessions are authenticated and encrypted using established protocols and libraries.
- Users can inspect and revoke paired devices.
- Sync is opt-in by data category; cloud sync remains disabled until enabled by the user.
- Secrets, credentials, private keys, session tokens, and privileged system configuration are excluded from ordinary synchronization.
- Logs and diagnostics must not expose secrets or unnecessary personal data.
- Update metadata and distributed artifacts must be authenticated and integrity-checked by their platform update systems.

Please allow maintainers reasonable time to investigate and coordinate a fix before public disclosure.
