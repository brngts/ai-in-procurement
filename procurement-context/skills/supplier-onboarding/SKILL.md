---
name: supplier-onboarding
description: Onboard a new supplier from a messy request. Collects what's missing, runs the checks through the n8n "Check supplier" sub-workflow, and returns tier, reviews and approver. Use when someone asks to add, onboard, set up or create a new supplier or vendor.
---

# Supplier onboarding

Playbook: `playbooks/supplier-onboarding.md` · Tiers: `policies/supplier-risk-tiers.md`

## Steps
1. Read the request. Pull out: legal name, category, what we buy,
   expected 12-month value in EUR, what data they will see, VAT ID, contact.
2. Check `references/supplier-master.md` for an existing supplier in the same
   category. If there is a Preferred one, say so and ask why not them.
3. Call the sub-workflow **Check supplier** with the fields above.
   It runs sanctions, duplicate, risk tier and approver lookup. Use its
   answer as is. Don't work out the tier or the approver yourself.
4. Reply in the channel with: tier, checks passed or failed, next review and
   who approves it, and at most one question for what's missing.

## Workflows this skill calls
- `Check supplier` (n8n sub-workflow, exposed as a tool and over MCP)
  - in: name, country, vat_id, category, annual_value_eur, data_access
    (none | internal | personal)
  - out: tier, sanctions_ok, duplicate_of, approver, required_documents

## Never
- Create the supplier in the ERP yourself. A person does that after approval.
- Accept bank details from the request email.

## Example reply
Acme GmbH is **Tier 2**. Sanctions and duplicate checks passed.
Next: a security review, approved by the Head of IT.
One thing is missing: can you send me Acme's VAT ID?
