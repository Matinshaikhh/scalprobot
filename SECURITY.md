# Security policy

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/Matinshaikhh/scalprobot/security/advisories/new) if enabled. If unavailable, request a private reporting channel through a minimal issue without including vulnerability details or secrets.

Include the affected commit, environment, impact, reproduction steps and a suggested mitigation if available. Redact all credentials, account identifiers and private trading records.

Do not test against live trading accounts or systems without authorization.

## Scope

Security concerns include credential exposure, unintended order execution, incorrect risk enforcement, unauthorized access to trading data, and unsafe handling of persisted state.

## Operational precautions

Use demo accounts for testing, review configuration and broker constraints, and keep automated trading disabled until validation is complete. If a credential is exposed, revoke or rotate it promptly; deleting a file alone does not remove it from Git history.

No guaranteed response time or supported-version schedule is currently established.
