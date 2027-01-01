# Approval logic

Source of truth: notion: Procurement / Approval logic
(https://www.notion.so/your-workspace/approval-logic)
Owner: Procurement lead · Last reviewed: 2027-01

**Always fetch the live page first.** If you can't reach it, use the table
below and say in your answer that you used the repo copy.

## Who approves a purchase
Amount = total contract value for the first 12 months, net, in EUR.
Convert other currencies with the month's ECB rate, by script, not by hand.

| Amount (12 months, net) | Approver |
|---|---|
| Up to 10,000 EUR | Budget owner |
| 10,000 to 50,000 EUR | Head of department |
| Above 50,000 EUR | CFO |

## Added on top, by risk tier
See `policies/supplier-risk-tiers.md`.

| Tier | Extra approval |
|---|---|
| Tier 1 | None |
| Tier 2 | Security review, approved by the Head of IT |
| Tier 3 | Security review (Head of IT), DPA checked by Legal, and the CFO regardless of amount |

## Never
- Split one purchase into smaller orders to stay under a limit.
- Approve on behalf of someone who is out of office. Use their named deputy.

Process map: `diagrams/approval-flow.mmd`
