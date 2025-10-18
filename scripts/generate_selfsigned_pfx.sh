#!/usr/bin/env bash
set -euo pipefail
# Generates a self-signed certificate + PFX suitable for CI testing
# Usage: generate_selfsigned_pfx.sh output.pfx "CN=Test Cert" pfxpassword

if [ "$#" -lt 3 ]; then
  echo "Usage: $0 output.pfx \"Common Name\" pfx-password"
  echo "Example: $0 test.pfx \"CN=epub2pdf CI Test\" secretpass"
  exit 2
fi

OUT_PFX="$1"
CN_STR="$2"
PFX_PASS="$3"

TMPDIR=$(mktemp -d)
cleanup() { rm -rf "$TMPDIR"; }
trap cleanup EXIT

KEY="$TMPDIR/key.pem"
CRT="$TMPDIR/cert.pem"

echo "Generating RSA key..."
openssl genrsa -out "$KEY" 2048

echo "Generating self-signed cert ($CN_STR)..."
openssl req -new -x509 -key "$KEY" -out "$CRT" -days 365 -subj "/${CN_STR}"

echo "Creating PFX: $OUT_PFX"
openssl pkcs12 -export -out "$OUT_PFX" -inkey "$KEY" -in "$CRT" -password pass:"$PFX_PASS"

echo "Generated $OUT_PFX"
echo
echo "Base64 value (suitable for putting into a GitHub secret):"
base64 -w0 "$OUT_PFX" || base64 "$OUT_PFX"
