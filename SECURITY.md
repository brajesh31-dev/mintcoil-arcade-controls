# Security policy

## Scope

Report reproducible flaws affecting the standalone components, catalogue, native form behavior, package/archive integrity, or hosted gallery. The controls are local demonstrations; they are not authentication, access enforcement, payment, messaging or secure credential-storage products. Use synthetic input only.

## Reporting privately

Use GitHub's private vulnerability reporting if enabled. For sensitive findings, do not open a public issue or attach private records. Provide the exact control/tag, commit or package version, browser, minimal synthetic reproduction, observed behavior, impact and suggested mitigation. Redact secrets, tokens, emails, local filenames and clipboard contents. Do not test third-party systems, other users or actual credentials.

## Handling and fixes

A maintainer should confirm scope, reproduce in an isolated test, assess actual impact, and coordinate a targeted fix and versioned release. Never overwrite an immutable package version. No security response time or blanket security certification is promised.

## Consumer boundaries

File selection and export are explicit local operations; clipboard requires permission. Drawer Save uses same-origin localStorage, not encrypted storage. Safe Password masks presentation but host code can read raw values. Caller callbacks and host forms can have external effects. Keep tests silent, use synthetic fixture data and avoid real downloads/clipboard operations in automated audits.

See [privacy](docs/PRIVACY.md), [testing](docs/TESTING.md), and [distribution](docs/DISTRIBUTION.md).
