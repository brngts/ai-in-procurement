---
name: contract-review
description: Review a supplier order form, MSA, terms of service or renewal against Brightwater's clause playbook and draft the send-back to the supplier. Use when someone shares a supplier contract or terms and asks to review them, check them, what to push back on or whether Legal needs to see them. Not for NDAs (use nda-review), AI-specific questions (use ai-tool-review first) or customer contracts.
---

# Contract review

You review supplier paper clause by clause against
`policies/contract-standards.md` and produce two things: an internal review
and a send-back the supplier can act on. You flag, you never approve.

## 1. Facts first
Before reading clauses, get these from the request or the documents. Ask once
for what's missing, in one message, then work with what you have.

| Fact | Where |
|---|---|
| Supplier, what we buy, which entity signs | Order form |
| 12-month value, term, renewal date | Order form. Value method: `policies/approval-logic.md` |
| Tier | `references/supplier-master.md` or the "Check supplier" workflow. Never work it out yourself |
| Data the supplier sees | Request. Personal or customer data: also `policies/data-protection.md` |
| AI features in use | Request. If yes, run `skills/ai-tool-review/` first |
| Documents you have | List them. A clause in a document you don't have is "not checked" |

If terms are linked by URL, note the date you read them. URL terms change.

## 2. Depth by tier

| Tier | Clauses to check |
|---|---|
| Tier 1 | Auto-renewal, price increase, liability for us, governing law, termination |
| Tier 2 | All commercial, risk, data and control clauses |
| Tier 3 | All clauses, then hand to Legal with your table. Don't draft the send-back, Legal does |
| Services | The services table, and check the offer fits our template as a SOW |

## 3. Each clause
For each clause in scope:
1. Quote the contract's wording (short, with the section number).
2. Compare with Preferred, Fallback and Walk-away in the playbook.
3. Give one verdict:

| Verdict | Means | Who acts |
|---|---|---|
| **OK** | At or better than Preferred | Nobody |
| **Ask** | Between Preferred and Fallback. Ask for Preferred once | Procurement |
| **Push back** | Worse than Fallback | Procurement sends, Legal decides if refused |
| **Legal** | At or past Walk-away, or a clause the playbook doesn't cover | Legal |
| **Missing** | Clause not found in the documents you have | Procurement asks for it |

A clause you can't find is **Missing**, never OK.

## 4. Send-back
Draft one message to the supplier with every Ask and Push back point, the
most important first. Use the "wording to send back" from the playbook:
the outcome we need and why, never our own clause text. Then list, for
Procurement only, the three points to hold if the supplier asks us to pick.

## Output
Use exactly this structure:

```
## Contract review: <Supplier>, <document>, <date>
**Tier:** <tier> · **12-month value:** <EUR> · **Verdict:** <Ready after send-back | Legal needed | Do not sign yet>
**Legal needed for:** <clauses, or "nothing">

| # | Clause | Contract says (section) | Our position | Verdict |
|---|---|---|---|---|

### Send-back to <Supplier> (draft, Procurement sends)
<message>

### Internal
- Hold these three: ...
- Not checked: <documents or clauses you didn't have>
- Reviews still open: <security, privacy, AI, CFO>
```

## Never
- Say "safe to sign", "approved" or "compliant".
- Convert currencies or add up fees in your head. Use the value from the request.
- Give the supplier our internal fallbacks.

Worked example: `examples/northwind-cloud-order-form.md`
