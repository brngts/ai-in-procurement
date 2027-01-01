# Supplier onboarding playbook

Owner: Procurement lead
Automated by: `skills/supplier-onboarding/` + n8n sub-workflow "Check supplier"

## Before anything
Is there already a supplier for this? Check `references/supplier-master.md`
(same category, status Preferred). If yes, use them or write down why not.

## Steps
1. Collect: legal name, address, VAT ID, contact, category, what we buy,
   expected 12-month value, what data they will see.
2. Sanctions check (sub-workflow, automatic).
3. Duplicate check in the ERP (sub-workflow, automatic).
4. Risk tier by rules (sub-workflow): `policies/supplier-risk-tiers.md`.
5. Reviews the tier needs: security, DPA, CFO.
6. Approver by amount: `policies/approval-logic.md`.
7. Bank details: verified by a call-back to a number we found ourselves,
   never one from the same email.
8. Create the supplier in the ERP. Add a line to `references/supplier-master.md`.

## Never
- Create a supplier before sanctions and duplicate checks pass.
- Accept bank details by email alone.

Process map: `diagrams/supplier-onboarding.mmd`
