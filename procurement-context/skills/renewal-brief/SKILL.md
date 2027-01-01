---
name: renewal-brief
description: Prepare a one-page renewal brief for a supplier contract coming up for renewal: usage, spend, options and a recommendation. Use when someone asks what to do about a renewal, or for the renewals due in the next 90 days.
---

# Renewal brief

Playbook: `playbooks/saas-renewal.md`

1. Find the contract in `references/supplier-master.md`: renewal date,
   notice period, owner, tier.
2. Get the numbers from systems, not memory: seats bought vs. active
   (vendor API or admin export), 12-month spend (ERP, via MCP or export).
3. Calculate utilisation and the right-sized seat count with a script or
   the workflow. Under 70% used: recommend cutting to active seats plus 10%.
4. Check the contract against `policies/contract-standards.md`: notice period,
   price increase cap, auto-renewal.
5. Approver by new 12-month value: `policies/approval-logic.md`.
6. Fill `outputs/templates/renewal-brief.md`. For a meeting, make it an HTML page.

## Output
The filled template. Top line: Renew as is · Renew smaller · Renegotiate · Exit,
with the date by which we must give notice.
