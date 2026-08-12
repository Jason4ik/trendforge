# TrendForge V1

TrendForge is a local-first macOS creator intelligence agent. It finds signals, organizes creator research, helps produce original drafts, and prepares distribution across YouTube, Meta, TikTok, and X. V1 runs in **ASSIST mode**: discovery and drafting can be automated, but every publish action requires explicit approval.

## What is implemented

- Tauri 2 + React/TypeScript desktop shell with a native macOS bundle identity
- FastAPI local control plane bound to loopback
- SQLite local state with WAL, foreign keys, busy timeout, audit events, and a persistent job queue
- Capability-based mock connectors for YouTube, Meta, TikTok, and X (no scraping)
- Rights/provenance states: `OWNED`, `COMMERCIAL_USE_ALLOWED`, `PERMISSION_REQUIRED`, `REFERENCE_ONLY`
- Transparent opportunity scoring, Creator Radar, media provenance, and content workflow models
- AI tool registry with per-tool approval policy
- macOS Keychain secret-store boundary via `keyring`; secrets never enter SQLite
- Publishing approval gate enforced by the backend, not only the UI

## Local run on macOS

Prerequisites: Python 3.11+, Node 20+, and Rust installed through `rustup` (Rust is needed for the native Tauri window).

```bash
cd "/Users/JasonYR/Documents/Codex/2026-08-08/referenced-chatgpt-conversation-this-is-an/outputs/trendforge"
chmod +x scripts/dev.sh
./scripts/dev.sh
```

On its first run, the launcher installs the JavaScript and Python dependencies automatically. This requires an internet connection. If it reports that Rust is missing, install Rust from [rustup.rs](https://rustup.rs), restart Terminal, and rerun the launcher.

Before making a release bundle, generate the full macOS icon set from the included identity artwork with `npm run tauri icon apps/desktop/src-tauri/icons/app-icon.svg`.

The script opens the native Tauri app. For browser-only UI development, start the API and run `npm run dev`.

### Manual setup

```bash
cd services/api
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8765

# another terminal, from repository root
npm install
npm run dev
```

Data is stored at `~/Library/Application Support/TrendForge/trendforge.db`. OAuth credentials belong in macOS Keychain under service `com.trendforge.desktop`. Set `TRENDFORGE_LOCAL_TOKEN` before starting the backend to require a bearer-like local request header for mutating endpoints.

## Verification

```bash
cd services/api && .venv/bin/pytest
cd ../.. && npm run build
```

See [Architecture](docs/ARCHITECTURE.md), [Security](docs/SECURITY.md), and [Connectors](docs/CONNECTORS.md).
