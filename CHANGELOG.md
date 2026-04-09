# OSINT Tool for LlamaIndex

## 0.1.0 (2026-04-10)

- Initial release
- `OSINTToolSpec` with 4 tool methods:
  - `get_enriched_reports(category?)` — 15-category intelligence briefings
  - `get_categories()` — category listing with confidence scores
  - `domain_recon(domain)` — DNS/WHOIS/IP reconnaissance
  - `social_lookup(username)` — social media profile lookup across 10 platforms
- API key authentication via `osint.ahsan-tariq-ai.xyz`
- Rate limit and error handling (401, 403, 429)
- Full test coverage with mocked API calls
