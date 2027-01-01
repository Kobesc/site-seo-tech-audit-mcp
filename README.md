# Website Technical SEO, Tech Stack, RDAP & AI Audit MCP Server

[![Apify Store](https://img.shields.io/badge/Apify_Store-Live-00C853?style=flat-square)](https://apify.com/kob3/site-seo-tech-audit-mcp)
[![MCP Transport](https://img.shields.io/badge/MCP-Streamable_HTTP-155E63?style=flat-square)](https://kob3--site-seo-tech-audit-mcp.apify.actor/mcp)
[![Pay Per Event](https://img.shields.io/badge/Pricing-Pay_Per_Event-blue?style=flat-square)](https://apify.com/kob3/site-seo-tech-audit-mcp#pricing)
[![Try Live Example](https://img.shields.io/badge/Live_Demo-Full_360_Audit-orange?style=flat-square)](https://apify.com/kob3/site-seo-tech-audit-mcp/examples/technical-seo-ai-readiness-audit)

Fast, pure-HTTP **Remote Streamable HTTP MCP Server** and concurrent **Batch Audit API** for **Technical SEO**, **AI-Crawlability / GEO (`GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `/llms.txt`)**, **JSON-LD Schema**, **RDAP Domain Intel**, **DNS & Email Authentication (MX/SPF/DMARC)**, **TLS Certificates**, and **70+ Tech-Stack Signatures**.

Zero headless browser. Zero external API keys. Deterministic 0–100 health scores and prioritized actionable issues.

* **Apify Store Page:** https://apify.com/kob3/site-seo-tech-audit-mcp
* **Live Example Task:** https://apify.com/kob3/site-seo-tech-audit-mcp/examples/technical-seo-ai-readiness-audit
* **Remote MCP Endpoint (Streamable HTTP):** `https://kob3--site-seo-tech-audit-mcp.apify.actor/mcp`
* **Apify Unified MCP URL:** `https://mcp.apify.com/?tools=actors,docs,kob3/site-seo-tech-audit-mcp`

> **Note:** This repository contains client configuration templates, MCP manifests, ready-to-import n8n workflows, and quickstart examples for connecting to the hosted Apify Actor & MCP server.

---

## MCP Tools Exposed (4 Tools)

| Tool | Parameters | Description |
| --- | --- | --- |
| `audit_website_full` | `url`, `include_sitemap_check=True` | Full 360° Technical SEO, GEO/AI readiness, JSON-LD, RDAP, DNS/Email-Auth, TLS, 70+ Tech Stack, scores & prioritized issues. |
| `detect_tech_stack_and_infra` | `url_or_domain` | Deterministic tech stack (CMS, frontend, CDN/hosting, analytics/pixels, CRM/payments), inferred email provider (MX), SPF/DMARC, TLS, and RDAP registrar/age. |
| `audit_seo_and_ai_readiness` | `url`, `include_sitemap_check=True` | Technical SEO metadata, JSON-LD schema (`@graph` flattening + syntax errors), `robots.txt` AI bot rules, `/llms.txt`, `/llms-full.txt`, and XML sitemap check. |
| `compare_sites` | `urls` (2–5 URLs) | Audits 2–5 competitor domains concurrently and returns a side-by-side comparison matrix with category leaders and top gaps. |

---

## Quick Connect (Claude, Cursor, VS Code, n8n)

Get a free Apify API token at https://console.apify.com/settings/integrations (Apify accounts include monthly free usage credits).

### Claude Desktop / Claude Code (`claude_desktop_config.json` or `.mcp.json`)

```json
{
  "mcpServers": {
    "site-seo-tech-audit": {
      "type": "streamable-http",
      "url": "https://kob3--site-seo-tech-audit-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```

### Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "site-seo-tech-audit": {
      "url": "https://kob3--site-seo-tech-audit-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```

### Via Apify's Unified MCP Server (`mcp.apify.com`)

```json
{
  "mcpServers": {
    "apify-site-seo-audit": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=actors,docs,kob3/site-seo-tech-audit-mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```

### n8n (MCP Client Tool or Ready-to-Import Lead Enrichment Workflow)

* **MCP Client Tool node:** Transport `HTTP Streamable`, Endpoint `https://kob3--site-seo-tech-audit-mcp.apify.actor/mcp`, Header Auth `Authorization: Bearer <YOUR_APIFY_API_TOKEN>`.
* **Bulk SEO / GEO / Tech-Stack Lead Enrichment Workflow:** Import [`workflows/n8n-seo-geo-lead-enrichment.json`](./workflows/n8n-seo-geo-lead-enrichment.json) directly into n8n.

---

## Batch API Modes & Pricing (Pay-Per-Event)

Pay only for completed website audits or MCP tool calls — no monthly subscription, with Store discounts on Starter/Scale/Business plans:

| Event | Price (Free Tier) | When Charged |
| --- | --- | --- |
| `site-audit-record` | $0.004 ($4.00 / 1,000) | Per completed domain in `full_audit` batch mode. |
| `light-audit-record` | $0.002 ($2.00 / 1,000) | Per completed domain in `seo_and_schema` or `domain_and_stack` batch mode. |
| `mcp-tool-call` | $0.005 ($5.00 / 1,000) | Per single-site Standby MCP tool call (and per valid URL in `compare_sites`). |
| `apify-actor-start` | $0.00005 | Automatic batch Actor run start. |

---

## Quickstart Files Included

* [`configs/claude_desktop_config.json`](./configs/claude_desktop_config.json) — Claude Desktop / Claude Code MCP config
* [`configs/cursor_mcp.json`](./configs/cursor_mcp.json) — Cursor MCP config
* [`workflows/n8n-seo-geo-lead-enrichment.json`](./workflows/n8n-seo-geo-lead-enrichment.json) — Ready-to-import n8n SEO/GEO + Tech-Stack enrichment workflow
* [`examples/quickstart.py`](./examples/quickstart.py) — Python script demonstrating Standby MCP JSON-RPC calls and Batch API runs
* [`server.json`](./server.json) — Remote MCP server manifest metadata

## License

MIT License for the client templates, workflow JSONs, and examples in this repository.
