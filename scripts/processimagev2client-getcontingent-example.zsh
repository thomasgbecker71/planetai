#!/bin/zsh
# copyright becker & partner consulting gmbh, 2025
# Created: 2025-08-31
# Example script to call get_contingent via curl

API_URL="${1:-https://localhost:8006/api/rpc/process-image/v2/get-contingent}"
USER="${2:-admin}"
PASS="${3:-password}"
FEATUREID="${4:-1}"

curl --insecure --cacert ./http_ssl_cert.pem -X POST "$API_URL" \
  -H 'Content-Type: application/json' \
  -d '{"authentication": {"login": "$USER", "password": "$PASS"}, "featureID": '$FEATUREID'}'
