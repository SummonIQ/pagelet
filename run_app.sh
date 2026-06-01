#!/usr/bin/env bash
set -euo pipefail

# Change to script directory
cd "$(dirname "$0")"

VENV_DIR=".venv"
PY=${PYTHON:-python3}

# Parse options
ENGINE="qt"  # qt|webkit
URL_ARG=""
for arg in "$@"; do
  case "$arg" in
    --webkit)
      ENGINE="webkit";
      shift;
      ;;
    http://*|https://*)
      URL_ARG="$arg";
      shift;
      ;;
    *)
      # ignore unknowns for now
      ;;
  esac
done

# Create venv if missing
if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment at $VENV_DIR..."
  "$PY" -m venv "$VENV_DIR"
fi

# Upgrade pip tooling
"$VENV_DIR/bin/python" -m pip install --upgrade pip setuptools wheel

# Install deps
"$VENV_DIR/bin/pip" install -r requirements.txt

# Optional: export URL
if [ -n "$URL_ARG" ]; then
  export BROWSER_FRAME_START_URL="$URL_ARG"
fi

# Launch the selected engine
if [ "$ENGINE" = "webkit" ]; then
  echo "Launching WebKit (WKWebView) variant..."
  exec "$VENV_DIR/bin/python" browser_frame_webkit.py
else
  echo "Launching PyQt WebEngine variant..."
  exec "$VENV_DIR/bin/python" browser_frame_app.py
fi
