# Supplier risk tiers

Source of truth: notion: Procurement / Supplier risk tiers
Owner: Procurement lead, with IT Security and the DPO · Last reviewed: 2027-01

The tier is set by rules, not by judgement. The n8n "Check supplier"
sub-workflow calculates it from data access and spend. "Business-critical"
is set by hand in the request. The highest matching tier wins.

| Tier | Any of these is true |
|---|---|
| Tier 3 (high) | Processes personal or customer data · Business-critical (we or our customers stop working if it's down) · Above 100,000 EUR a year |
| Tier 2 (medium) | Access to internal company data (no personal data) · 25,000 to 100,000 EUR a year |
| Tier 1 (low) | None of the above: no data access and under 25,000 EUR a year |

**Customer data** means anything our customers put into the Brightwater
platform (shipment data, files, logs) and anything they tell us in support.
**Personal data** means any information about an identifiable person,
including employees, candidates and customer contacts.
**Business-critical** means: an outage stops our product, our payroll, our
invoicing or our ability to close the books.

## What each tier needs before signature

| Check | Tier 1 | Tier 2 | Tier 3 | Owner |
|---|---|---|---|---|
| Sanctions and duplicate check | Yes | Yes | Yes | Workflow |
| Supplier form, VAT ID, bank details verified by call-back | Yes | Yes | Yes | Procurement |
| NDA signed | No | Yes | Yes | Procurement |
| Security review (questionnaire or SOC 2 / ISO 27001 report) | No | Yes | Yes, plus pen test summary | Head of IT |
| DPA and sub-processor list | If any personal data | If any personal data | Yes | Legal, DPO |
| Contract review against `policies/contract-standards.md` | Light (5 clauses) | Full | Full, Legal signs off | Procurement, Legal |
| Exit plan (how we get our data out) | No | If business data is stored | Yes | Budget owner |
| CFO sign-off | By amount | By amount | Always | CFO |
| Re-review | Never | Every 2 years | Every year, and on any scope change | Procurement |

The light contract review for Tier 1 checks five clauses: auto-renewal,
price increase, liability for us, governing law, termination.

## Changes that reopen the tier
A supplier is re-tiered when any of these change: the data it sees, a new AI
feature that touches our data, a new entity or country using it, or the
12-month value crosses a tier line.

## Example
Acme GmbH, cloud hosting, about 40,000 EUR a year, internal data only, no
personal data: **Tier 2**. Needs an NDA and a security review approved by the
Head of IT. Approver by amount: Head of department.
