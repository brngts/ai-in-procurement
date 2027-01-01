---
name: renewal-brief
description: Prepare a one-page renewal brief for a supplier contract: usage, spend, changes since signature, options and a recommendation with the notice deadline. Use when someone asks what to do about a renewal, or for the renewals due in the next 90 days.
---

# Renewal brief

Playbook: `playbooks/saas-renewal.md` · Template: `outputs/templates/renewal-brief.md`

## 1. The contract
From `references/supplier-master.md`: renewal date, notice period, owner,
tier. Notice deadline = renewal date minus notice period, computed by script.
**If the deadline is within 14 days, say so in the first line.**

## 2. The numbers (from systems, never memory)
- Seats bought vs. active in the last 30 days (vendor API or admin export).
- 12-month spend (ERP, via MCP or export). Usage-based: committed vs. actual by month.
- Utilisation and right-sized seats: by script. Rule: under 70% used, propose
  active seats plus 10%.

## 3. What changed since we signed
Four checks. Any "yes" reopens the matching review.

| Check | Reopens |
|---|---|
| URL terms differ from the signed PDF | Contract review (`skills/contract-review/`) |
| New data in the tool, or new teams or entities using it | Tier (`policies/supplier-risk-tiers.md`) |
| AI features switched on or added by the vendor | AI review (`skills/ai-tool-review/`) |
| Two or more major outages, or open security findings | Security review |

## 4. Recommend
Use the decision table in the playbook: Renew as is · Renew smaller ·
Renegotiate · Exit. One recommendation, with the reason in one line.

## 5. Approver
By the new 12-month value: `policies/approval-logic.md`.

## Output
The filled template. For a meeting, an HTML page built from it.
Example: `outputs/examples/2027-01-brightline-data-renewal-brief.md`.
