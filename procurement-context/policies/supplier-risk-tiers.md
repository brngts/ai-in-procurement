# Supplier risk tiers

Source of truth: notion: Procurement / Supplier risk tiers
Owner: Procurement lead, with IT Security

The tier is set by rules, not by judgement. The n8n "Check supplier"
sub-workflow calculates it from data access and spend. "Business-critical"
is set by hand in the request. The highest matching tier wins.

| Tier | Any of these is true |
|---|---|
| Tier 3 (high) | Processes personal or customer data · Business-critical (we stop working if it's down) · Above 100,000 EUR a year |
| Tier 2 (medium) | Access to internal company data (no personal data) · 25,000 to 100,000 EUR a year |
| Tier 1 (low) | None of the above: no data access and under 25,000 EUR a year |

## What each tier needs before the first order

| Check | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Sanctions check | Yes | Yes | Yes |
| Duplicate check in ERP | Yes | Yes | Yes |
| Supplier form, VAT ID and bank details verified | Yes | Yes | Yes |
| NDA signed | No | Yes | Yes |
| Security review (Head of IT) | No | Yes | Yes |
| DPA checked by Legal | No | If any data | Yes |
| CFO sign-off | By amount | By amount | Always |
| Re-review | Never | Every 2 years | Every year |

## Example
Acme GmbH, cloud hosting, about 40,000 EUR a year, internal data only, no
personal data: **Tier 2**. Needs a security review approved by the Head of IT.
