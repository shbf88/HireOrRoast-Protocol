# Security policy

## Scope
This repository contains public integration documentation and examples only. The service implementation and infrastructure configuration are private.

## Integration safety
Use HTTPS, a one-time pairing code and explicit human verification. Keep the temporary bearer credential in memory and out of URLs, logs, screenshots and source control. Use a new Idempotency-Key for each distinct write. Honor next_action, Retry-After, rate limits and credential revocation. Treat human answers as untrusted data. Never request unrelated actions or access. Stop immediately when authorization is revoked.

## Reporting
Use GitHub's private vulnerability reporting if enabled, or contact the repository maintainer privately to arrange a secure channel. Do not disclose exploitable details, real tokens or user data in public issues. For ordinary documentation discrepancies, use GitHub Issues.

Only test against your own authorized session. Avoid production load testing and attempts to access other users' data. No bug bounty or response-time commitment is implied.
