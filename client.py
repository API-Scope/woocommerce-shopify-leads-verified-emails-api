#!/usr/bin/env python3
"""Shopify vs. WooCommerce Store Lead Segmenter & CSV Exporter.

Usage:
    export APIFY_TOKEN="apify_api_..."
    python client.py --platform woocommerce --only-email --exclude-tech klaviyo --out woo_leads.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import urllib.request
from typing import Any

STANDBY_URL = "https://api-scope--shopify-woocommerce-stores-leads.apify.actor"


def query_stores(token: str, payload: dict[str, Any]) -> list[dict[str, Any]]:
    req = urllib.request.Request(
        STANDBY_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8")).get("items") or []


def main() -> None:
    ap = argparse.ArgumentParser(description="Export segmented Shopify & WooCommerce leads with MX emails & tech filters.")
    ap.add_argument("--platform", default="all", choices=["all", "shopify", "woocommerce"])
    ap.add_argument("--query", default="", help="Optional store niche keyword")
    ap.add_argument("--countries", default="", help="ISO-2 codes comma-separated")
    ap.add_argument("--require-tech", default="")
    ap.add_argument("--exclude-tech", default="")
    ap.add_argument("--only-email", action="store_true")
    ap.add_argument("--has-instagram", action="store_true")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--compare", action="store_true", help="Print side-by-side sample email/IG coverage")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_TOKEN first (free trial: https://apify.com/api_scope/shopify-woocommerce-stores-leads)")

    split = lambda s: [x.strip() for x in s.split(",") if x.strip()]
    if args.compare:
        for plat in ("shopify", "woocommerce"):
            rows = query_stores(token, {"platform": plat, "limit": args.limit})
            n = max(1, len(rows))
            em = sum(1 for r in rows if r.get("primaryEmail"))
            ig = sum(1 for r in rows if "instagram" in json.dumps(r.get("socials") or {}).lower())
            kl = sum(1 for r in rows if "klaviyo" in json.dumps(r.get("techStack") or []).lower())
            print(f"{plat:<12} n={len(rows):<4} email={em/n*100:5.1f}%  ig={ig/n*100:5.1f}%  klaviyo={kl/n*100:5.1f}%")
        return

    payload = {
        "platform": args.platform,
        "category_query": args.query,
        "countries": split(args.countries),
        "required_tech": split(args.require_tech),
        "exclude_tech": split(args.exclude_tech),
        "only_with_email": args.only_email,
        "has_instagram": args.has_instagram,
        "limit": args.limit,
    }
    rows = query_stores(token, payload)
    if args.out:
        cols = ["domain", "companyName", "platformType", "countryCode", "primaryEmail", "mxProvider", "techStack"]
        with open(args.out, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            for r in rows:
                w.writerow({
                    "domain": r.get("domain", ""),
                    "companyName": r.get("companyName", ""),
                    "platformType": r.get("platformType", ""),
                    "countryCode": r.get("countryCode", ""),
                    "primaryEmail": r.get("primaryEmail", ""),
                    "mxProvider": r.get("mxProvider", ""),
                    "techStack": ", ".join(r.get("techStack") or []) if isinstance(r.get("techStack"), list) else str(r.get("techStack") or ""),
                })
        print(f"Wrote {len(rows)} store leads -> {args.out}")
    else:
        print(json.dumps(rows, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
