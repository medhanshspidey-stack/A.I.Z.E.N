#!/usr/bin/env bash
# aizen-wrapper.sh — symlinked to ~/.local/bin/aizen.
# Activates the managed venv and execs the real aizen CLI.

OPENJARVIS_HOME="${OPENJARVIS_HOME:-$HOME/.aizen}"
VENV="$OPENJARVIS_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "aizen: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://aizen.ai/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/aizen" "$@"
