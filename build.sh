#!/usr/bin/env bash
# Simple CLI wrapper to build packages using build.py
set -euo pipefail
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
PYTHON="${SCRIPT_DIR}/.epub2pdf/bin/python"
if [ ! -x "$PYTHON" ]; then
  PYTHON=python3
fi

usage(){
  cat <<EOF
Usage: $0 --target <linux|windows|macos> --format <onefile|onedir>

Example: $0 --target linux --format onefile
EOF
}

TARGET="linux"
FORMAT="onefile"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2;;
    --format) FORMAT="$2"; shift 2;;
    -h|--help) usage; exit 0;;
    *) echo "Unknown arg: $1"; usage; exit 1;;
  esac
done

# Map to pyinstaller flags
if [ "$FORMAT" = "onefile" ]; then
  MODE="--onefile"
else
  MODE="--onedir"
fi

if [ "$TARGET" != "linux" ]; then
  echo "Cross-building for $TARGET is not supported locally. Use CI for cross-platform builds."
  exit 1
fi

# Run pyinstaller
"$PYTHON" -m PyInstaller $MODE --name epub2pdf --add-data "assets:assets" pyinstaller.spec

echo "Build finished. Check dist/ for output." 
