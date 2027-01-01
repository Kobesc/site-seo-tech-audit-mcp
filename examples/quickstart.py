"""Quickstart example for kob3/site-seo-tech-audit-mcp (Standby MCP + Batch API)."""

import json
import os
import urllib.request

APIFY_TOKEN = os.environ["APIFY_API_TOKEN"]
MCP_URL = "https://kob3--site-seo-tech-audit-mcp.apify.actor/mcp"
BATCH_URL = "https://api.apify.com/v2/acts/kob3~site-seo-tech-audit-mcp/run-sync-get-dataset-items"


def call_mcp_tool(tool_name: str, arguments: dict) -> str:
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }).encode("utf-8")
    req = urllib.request.Request(
        MCP_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {APIFY_TOKEN}",
            "Accept": "application/json, text/event-stream",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def run_batch_audit(urls: list[str], mode: str = "full_audit") -> list[dict]:
    payload = json.dumps({
        "urls": urls,
        "mode": mode,
        "includeSitemapCheck": True,
        "maxConcurrency": 5,
    }).encode("utf-8")
    req = urllib.request.Request(
        BATCH_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {APIFY_TOKEN}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    print("=== Live Standby MCP: Full 360 Site Audit for stripe.com ===")
    print(call_mcp_tool("audit_website_full", {
        "url": "https://stripe.com",
        "include_sitemap_check": False,
    }))
