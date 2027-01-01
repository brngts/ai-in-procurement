# Supplier onboarding playbook

Owner: Procurement lead
Automated by: `skills/supplier-onboarding/` + n8n sub-workflows "Check supplier"
and "Create supplier" · Process map: `diagrams/supplier-onboarding.mmd`

## Before anything
Is there already a supplier for this? Check `references/supplier-master.md`
(same category, status Preferred). If yes, use them or write down why not.

## Steps
1. **Collect six facts:** legal name, country, VAT ID, what we buy, expected
   12-month value, what data they will see (none, internal, personal). Plus a
   contact email.
2. **Checks (workflow, automatic):** VAT ID in EU VIES, sanctions, duplicate
   in the supplier list.
3. **Risk tier by rules (workflow):** `policies/supplier-risk-tiers.md`.
4. **Reviews the tier needs:** NDA, security, DPA, CFO. Started in parallel
   (`playbooks/intake-to-signature.md`).
5. **Approver by amount:** `policies/approval-logic.md`.
6. **Bank details:** verified by a call-back to a number we found ourselves,
   never one from the same email. Two people in Finance confirm the change.
7. **Create the supplier** in the ERP after a person approves. Status
   "Pending documents" until the checklist is complete.
8. **Add a line** to `references/supplier-master.md`.

## Never
- Create a supplier before sanctions and duplicate checks pass.
- Accept bank details by email alone.
- Onboard a supplier outside the EU on the VAT check alone. Outside the EU,
  Finance checks the registration by hand.
