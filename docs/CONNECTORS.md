# Connector contract

Every connector reports `platform`, `adapter`, `configured`, and a capability set drawn from `discover`, `read_analytics`, `create_draft`, `publish`, and `oauth`.

V1 adapters are deterministic mocks. They exercise the full application boundary without pretending that credentials exist. Production implementations must use official APIs and honor rate limits, review requirements, user-granted scopes, content rights, and platform monetization rules. No scraping or password automation belongs behind this interface.

Publishing remains gated even when a connector reports the `publish` capability. The control plane must receive a user approval tied to the exact content revision and platform target, then write an audit event.

