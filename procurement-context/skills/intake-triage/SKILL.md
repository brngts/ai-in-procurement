---
name: intake-triage
description: Turn a purchase request from Slack, email or a form into a complete request with the right route, reviews and approver. Use when someone says they want to buy, renew or try something, asks "can I buy this", or posts in #purchase-requests.
---

# Intake triage

Playbook: `playbooks/intake-to-signature.md`

## 1. Pull out the facts

| Fact | Notes |
|---|---|
| What and why | One line each. "Why" is the problem, not the product |
| Supplier | If known. Check `references/supplier-master.md` |
| Budget owner and cost centre | `references/cost-centers.md` |
| 12-month value, net EUR | Method in `policies/approval-logic.md`. Usage-based: ask for the forecast |
| Start date, and any deadline | Quote expiry, project start |
| Data the supplier will see | none / internal / personal / customer data |
| AI features | Will anyone use AI features on our data? yes / no / not sure |
| New, renewal or extension | Renewal: see route below |
| Already signed or paid? | If yes, say so first (see Stop signs in the playbook) |

## 2. Check before routing
- **Already owned?** Same category in `references/supplier-master.md` and
  `knowledge/category-notes.md`. Say so before anything else, with the owner.
- **Known issue?** Search `knowledge/decision-log.md` and
  `knowledge/lessons-learned.md` for the supplier or category.

## 3. Route, by rule

| If | Route |
|---|---|
| Existing supplier, same scope, up to 25,000 EUR | Purchase request |
| Above 25,000 EUR | Three quotes or RFP (`playbooks/rfp.md`) |
| New supplier | `skills/supplier-onboarding/` |
| Renewal | `skills/renewal-brief/` |
| AI tool or AI feature | `skills/ai-tool-review/` in parallel |
| Individual contractor or agency | `playbooks/contractors-and-agencies.md` |

"Not sure" on data or AI routes to the stricter option.

## 4. Reviews and approver
- Tier from the "Check supplier" workflow, never your own estimate.
- Reviews from the table in `policies/approval-logic.md`, section 2.
- Approver from `policies/approval-logic.md`, section 1.

## 5. Ask once
Ask for everything that's missing in one message. Never one question at a time.

## Output
A summary the requester can confirm with "yes":

```
**Request:** <what> from <supplier> for <team>
**Value:** <EUR, 12 months, method> · **Cost centre:** <code>
**Route:** <route> · **Tier:** <tier or "after check"> · **Reviews:** <list>
**Approver:** <role> · **Target date:** <from playbook stage times>
**Missing:** <list, or "nothing">
```
