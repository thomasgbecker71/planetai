#!/bin/zsh
# copyright becker & partner consulting gmbh, 2025
# Created: 2025-08-31
# Example script to call get_server_information via curl

# API_URL="${1:-https://localhost:8006/api/rpc/process-image/v2/get-server-information}"
API_URL="${1:-https://pic-rats-difficulties-dreams.trycloudflare.com/api/rpc/process-image/v2/get-server-information}"

curl --insecure --cacert ./http_ssl_cert.pem -X POST "$API_URL" -H 'Content-Type: application/json' -d '{}'
