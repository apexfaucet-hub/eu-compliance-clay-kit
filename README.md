# EU Compliance & Deliverability Kit for Clay.com, n8n & AI Agents

Zero-subscription, pay-per-call HTTP APIs (Stripe Card / USDC API Pass or x402 USDC on Base, Solana, Arc, BSC, X1) hosted on an EU server in Germany.

| Endpoint | Price | What it returns |
| --- | ---: | --- |
| `GET /api/x402/eu-lead-signal?domain=example.de` | **$0.05** | Google Fonts DSGVO check, inline trackers without CMP, § 5 DDG Impressum, SPF/DMARC, 0–100 risk score, ready-to-merge EN/DE Clay outreach hooks |
| `GET /api/x402/gdpr-cookie-witness?url=https://example.de` | **$0.12** | Isolated headless Chrome proof **without clicking Accept Cookies** (pre-consent cookies, 16 tracker networks, CMP, rendered pricing diff, SHA-256 witness hash) |
| `GET /api/x402/pangv-price-witness?url=https://shop.example.de/item` | **$0.15** | EU Omnibus Art. 6a & German § 11 PAngV 30-day lowest-price snapshot, rolling 90-day ledger, violation flags & Ed25519 + SHA-256 signature |
| `POST /api/x402/inbox-deliverability-xray` | **$0.15** | Live seed inbox + free poll URL (`/api/xray/report`) inspecting real transmitted SPF/DKIM/DMARC, RFC-8058 unsubscribe, links & spam risk |

## Quick Start (No Crypto Required)

- **Free $0.05 Trial Key**: `curl -s -X POST https://apexfaucet.xyz/api/pass/trial`
- **Stripe Card / USDC API Pass**: https://apexfaucet.xyz/pass/
- **MCP Server**: `https://apexfaucet.xyz/api/mcp/top` (`xyz.apexfaucet/pangv-witness`, `xyz.apexfaucet/dev-xray`, `xyz.apexfaucet/eu-compliance`)
- **Free Live Previews**:
  - https://apexfaucet.xyz/abmahnung-shield/
  - https://apexfaucet.xyz/dev-xray/
  - https://apexfaucet.xyz/pangv-witness/

## Files

- `clay/abmahnung-shield-http-enrichment.json` — Clay.com HTTP API enrichment column mapping
- `n8n/eu-abmahnung-and-pangv-workflow.json` — Importable n8n workflow (Webhook → EU Lead Signal → IF risk ≥ 50 → Headless GDPR Witness)
- `examples/scan-domains.mjs` — Zero-dependency Node 18+ bulk domain scanner (reads `APEX_API_KEY` from env)
- `examples/pangv-monitor.py` — Zero-dependency Python 3 daily § 11 PAngV snapshot archiver

*Note: Informational verification snapshots; not legal advice.*
