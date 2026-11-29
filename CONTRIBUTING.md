# Contributing to kOS-Core

Thanks for helping build the shared foundations of kOS Everywhere.

## Before proposing a change

- Open an issue for substantial protocol, schema, or compatibility changes.
- Check existing architecture decision records in docs/decisions.
- Keep platform-specific implementation details in the relevant OS or service repository.
- Never include credentials, private keys, real user data, or production secrets in examples or tests.

## Change process

1. Create a focused branch from main.
2. Make the smallest coherent change.
3. Update relevant documentation and schemas together.
4. Add or update examples and validation tests where applicable.
5. Open a pull request describing compatibility and security impact.

## Protocol and schema changes

- Prefer additive, backward-compatible changes within a schema major version.
- Do not silently change the meaning of an existing field.
- Mark deprecated fields and document a removal window.
- Include example payloads for new message types.
- Document supported client and service versions.
- Treat unknown optional fields as ignorable where safe; reject unknown critical requirements.

## Security-sensitive changes

Changes involving identity, pairing, cryptography, authentication, authorization, or sync permissions require explicit threat-model discussion. Use established, reviewed platform cryptographic libraries; do not invent cryptographic primitives or protocols.

## Style

- Use clear normative language: MUST, MUST NOT, SHOULD, and MAY only when requirements need precision.
- Use UTF-8 text and descriptive filenames.
- Keep JSON schemas valid and examples free of real personal data.

By contributing, you agree that your contributions are provided under the repository's Apache-2.0 license, subject to applicable third-party rights.
