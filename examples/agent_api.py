"""Synter through the Perplexity Agent API.

Prerequisites:
1. A Perplexity Project administrator adds https://mcp.synterai.com (or the read-only
   surface https://mcp.synterai.com/mcp/directory) as a Streamable HTTP connector on
   the Project connectors page and copies its connector ID.
2. Export PERPLEXITY_API_KEY and SYNTER_CONNECTOR_ID.
"""
import os
from perplexity import Perplexity

client = Perplexity()  # reads PERPLEXITY_API_KEY

response = client.responses.create(
    model=os.environ.get("PERPLEXITY_MODEL", "openai/gpt-5.6-terra"),
    input="List my connected ad accounts and summarize the last 30 days of spend, conversions, CPA, and ROAS by channel.",
    max_steps=12,
    tools=[
        {
            "type": "connector",
            "id": os.environ["SYNTER_CONNECTOR_ID"],
            "server_label": "synter",
            "server_description": "Synter hosted MCP for cross-channel advertising analytics, tracking audits, and approval-gated campaign planning across 30+ platforms.",
            "require_approval": "always",
        }
    ],
)

print(response.output_text)
