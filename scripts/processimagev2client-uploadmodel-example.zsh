#!/bin/zsh
# copyright becker & partner consulting gmbh, 2025
# Created: 2025-08-31
# Example script to call upload_model via curl

API_URL="${1:-https://localhost:8006/api/rpc/process-image/v2/upload-model}"
USER="${2:-admin}"
PASS="${3:-password}"
MODELFILE="${4:-model.bin}"
LABEL="${5:-label}"
TYPE="${6:-MODEL_LLM_CONFIG}"

MODEL_BYTES=$(base64 "$MODELFILE")

curl --insecure --cacert ./http_ssl_cert.pem -X POST "$API_URL" \
  -H 'Content-Type: application/json' \
  -d '{"authentication": {"login": "'$USER'", "password": "'$PASS'"}, "modelBytes": "'$MODEL_BYTES'", "label": "'$LABEL'", "type": "'$TYPE'"}'
