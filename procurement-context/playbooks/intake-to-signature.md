# Intake to signature

Owner: Procurement lead · Automated in parts by `skills/intake-triage/` and the
n8n sub-workflows · Process map: `diagrams/review-routing.mmd`

How a request goes from "can I buy this?" to a signed contract, who does what,
and how long each step should take.

## Stages and target times (working days)

| # | Stage | Who | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|---|
| 1 | Intake: request complete, route chosen | Requester, Procurement | 1 | 1 | 1 |
| 2 | Sourcing: quotes or RFP if above 25k | Procurement, budget owner | n/a or 5 | 5 to 10 | 10 to 20 |
| 3 | Reviews in parallel: security, privacy, AI, legal | Reviewers | 1 | 5 | 10 |
| 4 | Negotiation: send-backs, one round, then a second if needed | Procurement | 1 | 3 | 5 |
| 5 | Approval by amount | Approver | 1 | 2 | 2 |
| 6 | Signature and filing | Signatory, Procurement | 1 | 1 | 1 |
| | **Target end to end** (without sourcing) | | **3** | **10** | **20** |

## 1. Intake
- The request names: what, why, budget owner, cost centre, 12-month value,
  start date, supplier if known, what data the supplier will see, AI features.
- `skills/intake-triage/` checks for something we already own, sets the
  route and asks for what's missing in one message.
- The clock starts when the request is complete, not when it was first posted.

## 2. Sourcing
- Above 25,000 EUR: three quotes, or an RFP for complex needs (`playbooks/rfp.md`).
- Software: always ask for the plan comparison page and the price for the plan
  above ours. The security features we need (SSO, audit log) often sit there.

## 3. Reviews (parallel, never one after another)
Reviews start together as soon as the tier is known. Each reviewer gets the
documents in one message: order form, terms, DPA, security report.

| Review | Runs when | Reviewer | Output |
|---|---|---|---|
| Security | Tier 2 and 3 | Head of IT | Approved / approved with conditions / rejected |
| Privacy | Personal data beyond logins | DPO | DPA agreed, record updated |
| AI | AI feature in use, or AI tool or model | AI review group | Kind, conditions |
| Legal | Tier 3, anything past a fallback, our own paper changed | Legal | Positions for the send-back |
| Finance | Above 50k, prepayment, multi-year | CFO | Approval, budget check |

## 4. Negotiation
- Procurement sends **one consolidated send-back** with all points, ordered by
  importance, using the wording in `policies/contract-standards.md`.
- Keep a list of which three points we'd hold if the supplier pushes back.
- If the supplier refuses a point past its fallback: Legal decides, and the
  decision goes into `knowledge/decision-log.md`.

## 5. Approval and 6. Signature
- Approver by amount: `policies/approval-logic.md`. Reviews must be complete.
- The signed version goes into the contract repository with the order form,
  terms as of the signature date (PDF of the URL terms), DPA and security report.
- The renewal date and notice period go into `references/supplier-master.md`
  and the renewal calendar the same day.

## Stop signs
- Someone already signed or clicked through: tell the Procurement lead, run
  the reviews anyway, and get the DPA in place within 5 working days.
- The quote expires before the reviews can finish: ask the supplier to hold
  the price. Don't skip a review for a deadline.
