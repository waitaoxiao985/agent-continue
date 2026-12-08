#!/usr/bin/env bash
set -euo pipefail

if ! command -v node >/dev/null 2>&1; then
  echo "Error: Node.js (>=18) is required. Install from https://nodejs.org/" >&2
  exit 1
fi

SCRIPT_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

if [ "$#" -eq 0 ]; then
  set -- install --with-hooks
fi

if [ -n "$SCRIPT_DIR" ] && [ -f "$SCRIPT_DIR/bin/cli.mjs" ]; then
  exec node "$SCRIPT_DIR/bin/cli.mjs" "$@"
fi

TMP_DIR="$(mktemp -d)"
cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

if command -v git >/dev/null 2>&1; then
  git clone --depth 1 https://github.com/waitaoxiao985/agent-continue.git "$TMP_DIR/repo" >/dev/null 2>&1
  ENTRY_DIR="$TMP_DIR/repo"
else
  TAR_FILE="$TMP_DIR/repo.tar.gz"
  curl -fsSL "https://github.com/waitaoxiao985/agent-continue/archive/refs/heads/main.tar.gz" -o "$TAR_FILE"
  tar -xzf "$TAR_FILE" -C "$TMP_DIR"
  ENTRY_DIR="$TMP_DIR/agent-continue-main"
fi

exec node "$ENTRY_DIR/bin/cli.mjs" "$@"
