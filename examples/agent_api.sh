#!/usr/bin/env bash
# Call Synter via the Perplexity Agent API with approval required.
# Requires PERPLEXITY_API_KEY and SYNTER_CONNECTOR_ID.
set -euo pipefail
: "${PERPLEXITY_API_KEY:?}" "${SYNTER_CONNECTOR_ID:?}"

curl -sS "${PERPLEXITY_API_URL:-https://api.perplexity.ai/v1/responses}" \
  -H "Authorization: Bearer $PERPLEXITY_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<JSON
{
  "model": "openai/gpt-5.6-terra",
  "input": "List my connected ad accounts and summarize the last 30 days of spend, conversions, CPA, and ROAS by channel.",
  "max_steps": 12,
  "tools": [
    {
      "type": "connector",
      "id": "$SYNTER_CONNECTOR_ID",
      "server_label": "synter",
      "require_approval": "always"
    }
  ]
}
JSON
