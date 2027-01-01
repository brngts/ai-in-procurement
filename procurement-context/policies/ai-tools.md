# AI tools and AI features

Source of truth: notion: AI governance / Buying AI
Owner: AI review group (Head of IT, DPO, Legal, Procurement lead) · Last reviewed: 2027-01

AI shows up in three ways. Each gets a different depth of review.

| Kind | Example | Review |
|---|---|---|
| **AI feature** in a tool we already use | "Summarise" button in the helpdesk | Light: data use and opt-out, then switch on |
| **AI tool**, bought for its AI | Meeting notes assistant, AI writing tool | Full AI review (`skills/ai-tool-review/`) |
| **AI platform**, a model or API we build on | LLM API used in our product or internal agents | Full AI review plus Tier 3 as a minimum, Legal leads |

Anything that sends customer data to a model is reviewed as an AI platform.

## The eight AI questions
Asked of every AI tool and AI platform supplier. Answers go into the request.

1. **Training:** Is our data (inputs, outputs, files) used to train or improve
   any model, theirs or a provider's? Can it be switched off, and is it off by
   default on our plan?
2. **Model providers:** Which third-party models sit behind the product? Which
   company, which region?
3. **Retention:** How long are prompts and outputs kept, by them and by the
   model provider? Is zero retention available?
4. **Human access:** Can their staff read our prompts or outputs, for example
   for abuse monitoring or support? Under what controls?
5. **Model changes:** Do they tell us before they switch the model or provider?
6. **Output ownership:** Do we own the outputs, and can they be reused by them?
7. **Admin control:** Can an admin switch AI features on and off per team,
   and see who used them?
8. **Automated decisions:** Does the tool decide anything about people on its
   own (hiring, performance, credit)? If yes, the DPO decides before anything else.

## Positions

| Topic | Preferred | Fallback | Walk-away |
|---|---|---|---|
| Training on our data | Never, contractually | Off by default, opt-out documented before go-live | Training with no opt-out |
| Retention at model provider | Zero retention | 30 days max, for abuse monitoring only | Unlimited or undefined |
| Model provider changes | 30 days notice, right to leave | Published change log | Silent changes on an AI platform |
| Outputs | Ours, not reused | Ours, reused only in aggregate and anonymised | Supplier owns outputs |
| Customer data | Never sent to a model without an AI platform review | None | Customer data in an AI feature or AI tool |

## Before go-live: switch these on
- Training opt-out (screenshot in the request).
- SSO and enforced MFA.
- EU data region where offered.
- AI features off for teams that didn't ask for them.
- Audit log on, with access for IT.

## Why this matters
An AI feature can change what a supplier does with our data without any
change to the contract we signed. That is why AI features get a light
review when they're switched on, and why renewals ask the eight questions again.
