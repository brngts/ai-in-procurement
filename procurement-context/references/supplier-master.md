# Supplier master (extract)

Source of truth: the ERP supplier list. This is a read-only extract for
context, refreshed weekly by the n8n workflow "Export supplier master".
Don't edit by hand except to add a new supplier after onboarding.
All suppliers below are fictional.

| Supplier | Category | Status | Tier | Data | AI in use | Owner | Renews | Notice | 12-month spend |
|---|---|---|---|---|---|---|---|---|---|
| Northwind Cloud | Cloud hosting | Preferred | Tier 3 | Customer data | No | IT | 2027-02-14 | 90 days | see ERP |
| Brightline Data | Data and analytics SaaS | Preferred | Tier 2 | Internal | Yes (feature) | Finance | 2027-03-02 | 45 days | see ERP |
| Corvus Print | Print and marketing material | Approved | Tier 1 | None | No | Marketing | 2027-03-29 | 30 days | see ERP |
| Helix Legal Tech | Contract management SaaS | Preferred | Tier 2 | Internal | Yes (feature) | Legal | 2027-06-30 | 90 days | see ERP |
| Orbit Travel | Travel management | Preferred | Tier 3 | Personal | No | People | 2027-09-01 | 60 days | see ERP |
| Kestrel Consulting | IT consulting | Approved | Tier 2 | Internal | No | IT | per SOW | 30 days | see ERP |
| Wrenfield AI | AI meeting notes | In review | Tier 3 | Personal | Yes (tool) | Sales | n/a | n/a | n/a |
| Acme GmbH | Cloud hosting | In onboarding | Tier 2 | Internal | No | IT | n/a | n/a | n/a |

Spend is left out on purpose: get it live from the ERP (MCP or export) so
it's never stale. Status: Preferred (use first) · Approved · In review ·
In onboarding · Blocked. AI types: `policies/ai-tools.md`.
