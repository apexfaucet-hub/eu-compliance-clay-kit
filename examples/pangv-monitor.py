#!/usr/bin/env python3
"""Daily EU Omnibus / § 11 PAngV 30-day lowest-price cryptographic archiver."""
import json
import os
import sys
import urllib.parse
import urllib.request

API_KEY = os.environ.get("APEX_API_KEY", "")
URLS = sys.argv[1:]
if not API_KEY or not URLS:
    print("Usage: APEX_API_KEY=apx_your_key python3 examples/pangv-monitor.py <product_url> [...]", file=sys.stderr)
    sys.exit(1)

for target in URLS:
    endpoint = "https://apexfaucet.xyz/api/x402/pangv-price-witness?url=" + urllib.parse.quote(target, safe="")
    req = urllib.request.Request(endpoint, headers={"Authorization": f"Bearer {API_KEY}"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
        print(json.dumps(payload))
