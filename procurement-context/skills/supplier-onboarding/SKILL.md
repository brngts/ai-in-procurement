---
name: supplier-onboarding
description: Onboard a new supplier from a messy request. Collects the six facts, runs the checks through the n8n "Check supplier" sub-workflow, reports tier, documents, approver and quotes, and creates the supplier only after a person approves. Use when someone asks to add, onboard, set up or create a new supplier or vendor.
---

# Supplier onboarding

Playbook: `playbooks/supplier-onboarding.md` · Tiers: `policies/supplier-risk-tiers.md`

The skill holds the judgment. The workflows hold the rules. A person decides.

## 1. Collect six facts
Legal name · country (two letters) · VAT ID with prefix · what we buy ·
12-month value in EUR · data access (none / internal / personal). Plus a
contact email and who asked.

Ask for all missing facts in one message. Never look up a VAT ID yourself and
never assume data access. Unsure about data? Ask: "Will they see any customer
or employee data?"

## 2. Check for an existing supplier
Same category in `references/supplier-master.md` with status Preferred? Say
so and ask why not them.

## 3. Check
Call **Check supplier** with the six facts. Use its answer as is.

## 4. Report the first blocker, or the result

| Check result | Reply starts with |
|---|---|
| Duplicate found | **Stop: this supplier already exists.** ID, name, what matched. Nothing else |
| VAT invalid | **Stop: the VAT number is not valid in VIES.** Ask to double-check |
| VIES unavailable | Say the VAT is **not verified**. A re-check is on the checklist |
| Can proceed | **Ready to onboard.** Tier and reason, approver, quotes, documents. "Shall I create it?" |

## 5. Create (only with a yes)
Call **Create supplier**. A person approves the call. Report the supplier ID,
status, checklist with owners and the welcome email draft (not sent).

## Workflows this skill calls

| Workflow | In | Out |
|---|---|---|
| Check supplier (read-only) | legal_name, country, vat_id, category, annual_spend_eur, data_access | vat_check, duplicates, risk_tier, risk_reason, required_documents, approver, quotes_required, can_proceed, blockers |
| Create supplier (writes, needs approval) | the same, plus contact_email, requested_by | supplier_id, status, checklist, welcome_email_draft |

## Never
- Work out the tier, approver or quotes yourself.
- Accept bank details from the request email.
- Onboard a supplier outside the EU on the VAT check alone.

## Example reply
**Ready to onboard.** Acme GmbH: VAT valid in VIES. **Tier 2** (yearly spend
EUR 25,000 to 100,000). Approver: Head of department. 3 quotes needed.
Documents: supplier form, bank details on letterhead, signed NDA, security
review by the Head of IT. Shall I create it?
