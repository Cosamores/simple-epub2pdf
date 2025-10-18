#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then
  echo "Usage: $0 path/to/cert.pfx"
  exit 2
fi
PFX="$1"
if [ ! -f "$PFX" ]; then
  echo "File not found: $PFX"
  exit 2
fi
BASE64=$(base64 -w0 "$PFX")
echo "Add these to your repo secrets (e.g., GitHub):"
echo
echo "WINDOWS_SIGN_CERT='$BASE64'"
echo "# On GitHub set secret WINDOWS_SIGN_CERT to the base64 value and WINDOWS_SIGN_PASS to the PFX password"
echo
echo "For CI self-sign test (non-production) you can also set:"
echo "CI_TEST_PFX='$BASE64'"
echo "CI_TEST_PFX_PASS='your-pfx-password'"
echo "And set secret CI_SELF_SIGN to 'true' to enable the CI_SELF_SIGN test path."
