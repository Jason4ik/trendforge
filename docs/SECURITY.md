# Security model

- The API binds only to `127.0.0.1`; middleware rejects non-local Host headers.
- CORS is restricted to the Tauri origin and local development UI.
- A high-entropy `TRENDFORGE_LOCAL_TOKEN` can protect mutating calls.
- OAuth tokens and client secrets are stored in macOS Keychain, never SQLite or logs.
- The content policy gate requires explicit approval at the API boundary.
- The audit log records actor, action, target, timestamp, and non-secret details.
- Tauri uses a restrictive content security policy and has no shell plugin.
- External content is untrusted input. Connectors must normalize fields and never turn fetched text directly into tool instructions.

Before production: add signed local requests, OS-level daemon authentication, schema migrations, encrypted backups, dependency scanning, token refresh isolation, rate limits, and connector-specific permission scopes. Do not request write scopes until the user enables publishing for that connector.

