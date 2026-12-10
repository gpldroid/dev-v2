#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

: "${CLOUDFLARE_API_TOKEN:?Set CLOUDFLARE_API_TOKEN to a scoped Cloudflare API token}"
: "${CLOUDFLARE_ACCOUNT_ID:?Set CLOUDFLARE_ACCOUNT_ID to the Cloudflare account ID}"

command -v curl >/dev/null 2>&1 || {
  printf '%s\n' "curl is required to deploy the Worker." >&2
  exit 1
}

command -v python3 >/dev/null 2>&1 || {
  printf '%s\n' "python3 is required to validate the Cloudflare API response." >&2
  exit 1
}

metadata_file="$(mktemp)"
trap 'rm -f "$metadata_file"' EXIT

cat >"$metadata_file" <<'JSON'
{
  "main_module": "security-headers-worker.js",
  "compatibility_date": "2026-12-10",
  "observability": {
    "enabled": true,
    "head_sampling_rate": 1,
    "redact_query_string": true
  }
}
JSON

response="$(
  curl --fail-with-body --silent --show-error \
    --request PUT \
    --header "Authorization: Bearer ${CLOUDFLARE_API_TOKEN}" \
    --form "metadata=@${metadata_file};type=application/json" \
    --form "security-headers-worker.js=@${SCRIPT_DIR}/security-headers-worker.js;type=application/javascript+module" \
    "https://api.cloudflare.com/client/v4/accounts/${CLOUDFLARE_ACCOUNT_ID}/workers/scripts/larache-security-headers"
)"

printf '%s\n' "$response" | python3 -c '
import json
import sys

payload = json.load(sys.stdin)
if payload.get("success") is not True:
    print(json.dumps(payload, ensure_ascii=False, indent=2), file=sys.stderr)
    raise SystemExit("Cloudflare rejected the Worker deployment.")
result = payload.get("result") or {}
print("Deployed Worker:", result.get("id", "larache-security-headers"))
print("Deployment ID:", result.get("deployment_id", "not returned"))
'
