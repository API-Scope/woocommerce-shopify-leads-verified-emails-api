![woocommerce-shopify-leads-verified-emails-api](https://raw.githubusercontent.com/API-Scope/API-Scope/main/banner-p05-woo-shopify.png)

<p align="center">
  <a href="https://apify.com/api_scope/shopify-woocommerce-stores-leads"><img src="https://img.shields.io/badge/Live_API-Apify_Free_Trial-0EA5E9?style=for-the-badge&logo=apify&logoColor=white" alt="Apify Free Trial"/></a>
  <a href="https://dev.to/api-scope"><img src="https://img.shields.io/badge/Guides-DEV.to_@api--scope-0F172A?style=for-the-badge&logo=devdotto&logoColor=white" alt="DEV.to Guides"/></a>
  <img src="https://img.shields.io/badge/Python-Zero_Dependencies-10B981?style=for-the-badge&logo=python&logoColor=white" alt="Zero Dependencies"/>
</p>

## Overview

2027 benchmark & PAYG lead segmenter comparing 13,047 Shopify vs 2,795 WooCommerce stores (48.8% Woo MX email rate!).

- **Zero dependencies** (`urllib.request`, `argparse`, `csv`, `json` — Python 3.9+ stdlib only)
- **Zero proxies or headless browsers** — backed by API Scope's 24/7 pre-indexed vault
- **Zero-waste billing** — `$0.00` on empty runs, duplicates (`only_new: true`), or no-contact domains
- **MCP & AI Agent ready** (`https://mcp.apify.com`)

---

## Live 2027 Market Benchmark

![Shopify vs WooCommerce Lead-Gen Signals](https://raw.githubusercontent.com/API-Scope/API-Scope/main/chart-p05-woo-vs-shopify.png)

---

## Quick Start (30 Seconds)

1. Grab a free Apify API token (`$5.00/mo` free credits, no card required): **[API Scope on Apify Store](https://apify.com/api_scope/shopify-woocommerce-stores-leads)**
2. Run `client.py`:

```bash
export APIFY_TOKEN="apify_api_..."
python client.py --platform woocommerce --only-email --exclude-tech klaviyo --out woo_leads.csv
```

---

## MCP Config (Claude Desktop / Cursor)

```json
{
  "mcpServers": {
    "api-scope": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "api_scope/career-site-ats-jobs-api,api_scope/shopify-woocommerce-stores-leads,api_scope/contact-details-tech-stack-scraper,api_scope/google-ads-transparency-scraper-api,api_scope/google-trends-fast-breakouts-api"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

---

## Related Open-Source Clients

Explore all 15 open-source Python tools, playbooks, and live datasets on **[github.com/API-Scope](https://github.com/API-Scope)** and read the full engineering walkthroughs on **[dev.to/api-scope](https://dev.to/api-scope)**.
