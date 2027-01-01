# Approval logic

Source of truth: notion: Procurement / Approval logic
(https://www.notion.so/your-workspace/approval-logic)
Owner: Procurement lead, with the CFO · Last reviewed: 2027-01

**Always fetch the live page first.** If you can't reach it, use the tables
below and say in your answer that you used the repo copy.

## 1. Who approves the spend

| 12-month value, net EUR | Approver | Signs the contract |
|---|---|---|
| Up to 10,000 | Budget owner | Budget owner |
| 10,000 to 50,000 | Head of department | Head of department |
| Above 50,000 | CFO | CFO or a managing director |

The approver must not be the requester. If they are, it goes one level up.

## 2. What gets added by risk
The risk tier (`policies/supplier-risk-tiers.md`) adds reviews. Each review
is a sign-off in the request, not a comment.

| Tier | Added on top of the approver above |
|---|---|
| Tier 1 | Nothing |
| Tier 2 | Security review, approved by the Head of IT. NDA signed. |
| Tier 3 | Security review (Head of IT), DPA and contract checked by Legal, privacy review by the DPO, and the CFO regardless of amount |

Some topics add a review at any tier:

| If the request... | Added review | Policy |
|---|---|---|
| uses AI features on our data, or buys an AI model or API | AI review | `policies/ai-tools.md` |
| involves personal data beyond login details | Privacy review (DPO) | `policies/data-protection.md` |
| hires an individual contractor | People review (classification) | `playbooks/contractors-and-agencies.md` |
| commits to more than 36 months | CFO | `policies/contract-standards.md` |

## 3. How to measure the amount
Calculated by script or workflow, never by hand.

- **Fixed price:** everything we pay in the first 12 months, net, including
  one-off fees (setup, implementation, training).
- **Multi-year:** the approver is chosen by the 12-month value. The full
  commitment is shown in the request, and above 36 months the CFO signs too.
- **Usage-based:** the committed minimum plus the budget owner's forecast of
  overage for 12 months. No forecast: last 12 months of actuals plus 20%.
- **Foreign currency:** converted at the ECB reference rate of the last day of
  the previous month.
- **Renewals:** the new 12-month value, not the difference to last year.

## Never
- Split one purchase into smaller orders or contracts to stay under a limit.
- Approve on behalf of someone who is out of office. Use their named deputy.
- Treat a free trial as free if it auto-converts to paid. Measure the paid plan.

Process map: `diagrams/approval-flow.mmd`
