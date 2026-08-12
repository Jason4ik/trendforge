#!/bin/sh
set -eu
root_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)

if ! command -v python3 >/dev/null 2>&1; then
  echo "TrendForge requires Python 3.11 or newer." >&2
  exit 1
fi
if ! command -v npm >/dev/null 2>&1; then
  echo "TrendForge requires Node.js 20 or newer (including npm)." >&2
  exit 1
fi
if ! command -v cargo >/dev/null 2>&1; then
  echo "TrendForge requires Rust for the native macOS app." >&2
  echo "Install it from https://rustup.rs, restart Terminal, then run this script again." >&2
  exit 1
fi

cleanup() {
  if [ -n "${api_pid:-}" ]; then kill "$api_pid" 2>/dev/null || true; fi
}
trap cleanup EXIT INT TERM

cd "$root_dir"
if [ ! -x node_modules/.bin/tauri ]; then
  echo "Installing TrendForge desktop dependencies..."
  npm install
fi

cd "$root_dir/services/api"
if [ ! -x .venv/bin/uvicorn ]; then
  echo "Installing TrendForge backend dependencies..."
  [ -d .venv ] || python3 -m venv .venv
  .venv/bin/pip install -e '.[dev]'
fi
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8765 &
api_pid=$!
cd "$root_dir"
npm run tauri dev
