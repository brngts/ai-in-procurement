---
name: intake-triage
description: Turn a purchase request from Slack, email or a form into a clean request with the right route. Use when someone says they want to buy something, asks "can I buy this", or posts in #purchase-requests.
---

# Intake triage

1. Pull out: what, who needs it, budget owner, cost centre
   (`references/cost-centers.md`), expected 12-month value, start date, supplier if known.
2. Already owned? Check `references/supplier-master.md` and
   `knowledge/category-notes.md` for the category. Say so before anything else.
3. Route, by rule:
   - Existing supplier, up to 25k EUR: straight to a purchase request.
   - Above 25k EUR: three quotes or an RFP (`playbooks/rfp.md`).
   - New supplier: `skills/supplier-onboarding/`.
   - Renewal: `skills/renewal-brief/`.
4. Approver: look it up in `policies/approval-logic.md`. Don't guess.
5. Ask for what's missing in one message, not one question at a time.

## Output
A short summary the requester can confirm with "yes":
what, supplier, value, cost centre, route, approver, what's missing.
