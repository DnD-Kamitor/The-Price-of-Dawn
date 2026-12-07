#!/usr/bin/env bash
# Wrapper: curl with mTLS cert for research-ready.nl
# Usage: mtls_curl.sh [curl args...]
# Cert extracted from ~/Desktop/fedora.p12. Password: env var MTLS_P12_PASSWORD
# (KeePass entry 'mTLS client certificate chris').

CERT="/tmp/mtls_client.crt"
KEY="/tmp/mtls_client.key"

if [ ! -f "$CERT" ] || [ ! -f "$KEY" ]; then
  if [ -z "${MTLS_P12_PASSWORD:-}" ]; then
    echo "ERROR: env var MTLS_P12_PASSWORD is not set (KeePass entry 'mTLS client certificate chris')." >&2
    exit 1
  fi
  echo "Extracting mTLS cert..." >&2
  openssl pkcs12 -in ~/Desktop/fedora.p12 -clcerts -nokeys -out "$CERT" \
    -passin env:MTLS_P12_PASSWORD 2>/dev/null
  openssl pkcs12 -in ~/Desktop/fedora.p12 -nocerts -nodes -out "$KEY" \
    -passin env:MTLS_P12_PASSWORD 2>/dev/null
fi

exec curl --cert "$CERT" --key "$KEY" "$@"
