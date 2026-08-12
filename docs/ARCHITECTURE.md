# Architecture

```text
Tauri macOS shell
  └─ React UI (localhost:1420 in development)
       └─ FastAPI control plane (127.0.0.1:8765)
            ├─ SQLite WAL: models, queue, approvals, audit history
            ├─ macOS Keychain: OAuth tokens and client secrets
            ├─ Tool registry: AI-visible capabilities and approval policy
            └─ Platform connector boundary
                 ├─ YouTube mock → official YouTube Data API adapter later
                 ├─ Meta mock → official Instagram Graph / Facebook APIs later
                 ├─ TikTok mock → official TikTok developer APIs later
                 └─ X mock → official X API adapter later
```

The UI never owns policy. The backend rejects publish calls without explicit approval and records accepted publish attempts in the append-only audit table. The connectors expose capabilities so the control plane can check what each platform supports without platform-specific logic leaking across the product.

The background queue is durable. The V1 schema supports queued, running, succeeded, failed, and cancelled jobs; a future sidecar daemon can claim jobs transactionally and retry with platform-specific backoff.

Opportunity score is explainable: 30% velocity, 30% audience fit, 15% inverse competition, 15% originality potential, and 10% monetization potential. These weights should become per-workspace settings after real performance data exists.

Content moves through `IDEA → RESEARCH → DRAFTING → APPROVAL → SCHEDULED → PUBLISHED`, with `ARCHIVED` available from any editorial stage. Source media is separately classified for rights and provenance. A `REFERENCE_ONLY` asset may inspire research but must never be treated as reusable media.

