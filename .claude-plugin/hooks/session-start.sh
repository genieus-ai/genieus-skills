#!/bin/bash
# Auto-install genieus-creative-tools CLI on first Claude Code session.
# Uses ${CLAUDE_PLUGIN_DATA} for persistent venv across sessions.
# Only reinstalls when cli/pyproject.toml changes (hash-based check).

set -e

VENV_DIR="${CLAUDE_PLUGIN_DATA}/venv"
MANIFEST="${CLAUDE_PLUGIN_ROOT}/cli/pyproject.toml"
CACHED_HASH="${CLAUDE_PLUGIN_DATA}/.manifest-hash"

# Ensure data directory exists
mkdir -p "${CLAUDE_PLUGIN_DATA}"

# Compute current manifest hash (macOS md5 vs Linux md5sum)
if command -v md5sum &>/dev/null; then
  CURRENT_HASH=$(md5sum "$MANIFEST" | cut -d' ' -f1)
else
  CURRENT_HASH=$(md5 -q "$MANIFEST")
fi

# Skip if already installed and up-to-date
if [ -f "$CACHED_HASH" ] && [ "$(cat "$CACHED_HASH")" = "$CURRENT_HASH" ]; then
  # Just ensure PATH includes the venv bin
  export PATH="${VENV_DIR}/bin:$PATH"
  exit 0
fi

echo "Installing genieus-creative-tools..." >&2

# Create venv if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi

# Install/upgrade the CLI package
"${VENV_DIR}/bin/pip" install -q "${CLAUDE_PLUGIN_ROOT}/cli/"

# Cache hash for next session
echo "$CURRENT_HASH" > "$CACHED_HASH"

# Add to PATH
export PATH="${VENV_DIR}/bin:$PATH"

echo "genieus-creative-tools installed successfully." >&2
