---
name: ai-tool-review
description: Review an AI tool, an AI feature or an AI model API before Brightwater buys it or switches it on. Classifies it (AI feature, AI tool or AI platform), answers the eight AI questions from the vendor's documents, checks the positions and lists the settings to switch on before go-live. Use when someone wants to buy or try an AI tool, turn on an AI feature, or asks whether a vendor trains on our data.
---

# AI tool review

Policy: `policies/ai-tools.md` · Playbook: `playbooks/ai-tool-purchase.md`

## 1. Classify

| If... | Kind | Depth |
|---|---|---|
| It's a new AI feature in a tool we already have | AI feature | Questions 1, 3, 7 only |
| The tool is bought for its AI | AI tool | All eight questions, positions, settings |
| It's a model or API we build on, or customer data touches it | AI platform | Everything for an AI tool, then hand to Legal and the AI review group |

Also set the tier by rules (`policies/supplier-risk-tiers.md`) or from the
"Check supplier" workflow. AI type and tier are separate: a 5,000 EUR meeting
recorder can be Tier 3 because it hears personal data.

## 2. Answer the eight questions
From the vendor's DPA, terms, trust page and docs. For each question give the
answer, the source (document and section, or URL and date read) and a status:

| Status | Means |
|---|---|
| **Meets** | At Preferred in `policies/ai-tools.md` |
| **Fallback** | At Fallback, acceptable with the setting or opt-out documented |
| **Fails** | Past Walk-away |
| **Unknown** | Not in any document. Goes into the questions for the vendor |

"Unknown" is a finding, not a pass. Don't guess from marketing pages.

## 3. Check the plan
Protections often depend on the plan: free and starter plans tend to allow
training and lack SSO and audit logs. Name the plan we'd buy and say which
settings need a higher plan, with the price difference if the vendor publishes it.

## 4. Decide the route

| Result | Route |
|---|---|
| All Meets or Fallback, AI feature or AI tool | Procurement continues. Settings before go-live |
| Any Unknown | Send the vendor the open questions, pause the pilot if it uses real data |
| Any Fails, or AI platform | AI review group and Legal |
| Automated decisions about people | DPO first, before anything else |

## Output

```
## AI review: <Tool> (<plan>), <date>
**Kind:** <AI feature / AI tool / AI platform> · **Tier:** <tier> · **Route:** <continue | questions to vendor | AI review group and Legal | DPO first>

| # | Question | Answer | Source | Status |
|---|---|---|---|---|

### Switch on before go-live
- [ ] ...

### Questions for <Vendor> (draft, Procurement sends)
1. ...

### Not checked
- ...
```

## Never
- Treat "enterprise-grade security" or "we take privacy seriously" as an answer.
- Approve a pilot with customer data.

Worked example: `outputs/examples/2027-01-wrenfield-ai-review.md`
