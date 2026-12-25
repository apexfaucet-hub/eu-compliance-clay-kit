#!/usr/bin/env node
// Usage: APEX_API_KEY=apx_... node examples/scan-domains.mjs example.de heise.de
const key = process.env.APEX_API_KEY;
const domains = process.argv.slice(2);
if (!key || !domains.length) {
  console.error('Usage: APEX_API_KEY=apx_your_key node examples/scan-domains.mjs <domain1> [domain2...]');
  process.exit(1);
}
for (const dom of domains) {
  const url = `https://apexfaucet.xyz/api/x402/eu-lead-signal?domain=${encodeURIComponent(dom)}`;
  const res = await fetch(url, { headers: { Authorization: `Bearer ${key}` } });
  const data = await res.json();
  console.log(JSON.stringify({
    domain: dom,
    status: res.status,
    risk: data.abmahnungRiskScore,
    grade: data.grade,
    hookDe: data.clayOutreachHook && data.clayOutreachHook.de,
  }));
}
