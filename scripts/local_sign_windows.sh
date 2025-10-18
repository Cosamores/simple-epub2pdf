#!/usr/bin/env bash
set -euo pipefail
# Signs a Windows PE executable with a PFX using osslsigncode
# Usage: local_sign_windows.sh cert.pfx pfx-password input.exe output-signed.exe

if [ "$#" -ne 4 ]; then
  echo "Usage: $0 cert.pfx pfx-password input.exe output-signed.exe"
  exit 2
fi

PFX="$1"
PFX_PASS="$2"
IN_EXE="$3"
OUT_EXE="$4"

if ! command -v osslsigncode >/dev/null 2>&1; then
  echo "osslsigncode is required but not found. On Ubuntu: sudo apt install osslsigncode" >&2
  exit 3
fi

if [ ! -f "$PFX" ]; then
  echo "PFX not found: $PFX" >&2
  exit 2
fi
if [ ! -f "$IN_EXE" ]; then
  echo "Input exe not found: $IN_EXE" >&2
  exit 2
fi

echo "Signing $IN_EXE -> $OUT_EXE using $PFX"
osslsigncode sign -pkcs12 "$PFX" -pass "$PFX_PASS" -n "epub2pdf (self-signed)" -i "https://example.local/" -in "$IN_EXE" -out "$OUT_EXE"

echo "Signed: $OUT_EXE"
