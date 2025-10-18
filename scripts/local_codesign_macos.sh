#!/usr/bin/env bash
set -euo pipefail
# Ad-hoc signs a macOS binary or .app for CI/dev testing
# Usage: local_codesign_macos.sh path/to/app-or-binary

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 path/to/app-or-binary"
  exit 2
fi

TARGET="$1"

if ! command -v codesign >/dev/null 2>&1; then
  echo "codesign not found on PATH. This script should run on macOS." >&2
  exit 3
fi

echo "Performing ad-hoc codesign for $TARGET"
codesign --force --sign - "$TARGET"
echo "Done"
