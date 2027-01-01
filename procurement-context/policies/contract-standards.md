# Contract standards: the clause playbook

Source of truth: notion: Legal / Supplier contract standards
Owner: Legal (positions), Procurement lead (wording and process) · Changes need Legal review (see CODEOWNERS) · Last reviewed: 2027-01

For every clause: what we want (**Preferred**), what Procurement may accept
without Legal (**Fallback**), where we stop and Legal decides (**Walk-away**),
and the **wording to send back**. On Tier 1 and 2, Procurement sends
the wording in one email and tracks the answer per row. On Tier 3, Legal
marks up the document itself.

Anything worse than the fallback goes to Legal. Anything at or past the
walk-away is not signed without a Legal decision in `knowledge/decision-log.md`.

## Commercial

| Clause | Preferred | Fallback | Walk-away | Wording to send back |
|---|---|---|---|---|
| Payment terms | 60 days net | 30 days net | Prepayment above 10,000 EUR without CFO | "Our standard payment term is 60 days from a correct invoice. We can agree 30 days." |
| Term | 12 months | Up to 36 months with a price cap | Longer than 36 months | "We commit for 12 months. For a longer term we need a price cap for every year of it." |
| Auto-renewal | None, or renews only with a new order | Renews for 12 months max, notice 60 days or less | Notice above 90 days, or renewal for the original multi-year term | "Please change the renewal to 12 months with a notice period of 60 days, and send a reminder 30 days before the deadline." |
| Price increase | Fixed for the term | Capped at 5% or CPI a year, whichever is lower, with 90 days notice | Uncapped, or "list price at renewal" | "We need a cap on renewal increases so we can budget. We propose the lower of 5% or CPI." |
| Usage-based pricing | Overage at the committed unit rate, alerts at 80% and 100% | Overage up to 120% of the unit rate, with alerts | Automatic plan upgrades, or overage billed without usage data | "Overage should be billed at our contracted unit rate, with alerts before we reach the limit and usage data we can check." |
| Seat changes | Reduce seats at renewal, add any time at the same rate | Reduce by up to 20% at renewal | No reductions ever | "We need to be able to reduce seats at renewal to match actual use." |

## Risk

| Clause | Preferred | Fallback | Walk-away | Wording to send back |
|---|---|---|---|---|
| Liability cap (both sides) | 12 months of fees, mutual | 6 months of fees, mutual | Uncapped liability for us, or no liability at all for them | "We need a mutual cap of 12 months' fees. A cap that applies only to one side doesn't work for us." |
| Data breach and confidentiality | Outside the cap, or a separate cap of 3x annual fees | Separate cap of 2x annual fees | Covered only by the general cap on a Tier 3 supplier | "Because you'll hold our data, a data breach needs its own higher cap. We propose three times annual fees." |
| IP indemnity (they cover us) | Full defence and costs if their product infringes third-party IP | Capped at 2x annual fees | None | "Please confirm you defend us if the product itself infringes someone else's rights." |
| Our indemnities | Only for our misuse of the service | Plus claims from content we upload | Anything broader, or uncapped | "We can cover claims caused by our own content and misuse, nothing broader." |
| Insurance | Cyber and professional liability, proof on request | Their certificate, any reputable insurer | None for a Tier 3 supplier | "Please share your cyber and professional liability certificates." |

## Data and security

| Clause | Preferred | Fallback | Walk-away | Wording to send back |
|---|---|---|---|---|
| DPA | Signed, GDPR Art. 28, attached to the contract | Supplier's standard DPA, checked by the DPO | Personal data processed without a DPA | "Please send your DPA for signature before we start. We process personal data of our staff and customers in your tool." |
| Data location and transfers | EU/EEA hosting | Non-EU with SCCs or an adequacy decision, plus a transfer assessment | Transfer outside the EU with no legal basis | "Please confirm where our data is stored and which transfer mechanism covers any non-EU access." |
| Sub-processors | List in the DPA, 30 days notice of changes, right to object | Published list and email notice | No list, or changes without notice | "We need notice of new sub-processors and a right to object or leave." |
| Security incident | Notice within 48 hours | Within 72 hours | "Without undue delay" only, on a Tier 3 supplier | "Please commit to telling us about an incident affecting our data within 48 hours." |
| Use of our data | Only to provide the service to us | Plus anonymised usage statistics | Any other use, resale or sharing | "Our data may only be used to provide the service to us." |
| AI training on our data | Never, by them or their model providers | Off by default with a documented opt-out we switch on before use | Training allowed with no opt-out | See `policies/ai-tools.md` for the full AI clauses. |
| Exit and data return | Full export in a standard format, 30 days after end, then deletion with confirmation | 30 days export window | No export, or export only for a fee | "At the end we need 30 days to export all our data in a standard format, then written confirmation of deletion." |

## Control

| Clause | Preferred | Fallback | Walk-away | Wording to send back |
|---|---|---|---|---|
| Termination for convenience | 30 days notice | 90 days notice, or at each renewal | Only for cause on a multi-year term | "We need a way out if the service stops fitting. 30 days' notice works for us." |
| Changes to terms by URL | Fixed version attached to the order | Changes only with 60 days notice, and we can leave and get unused fees back | Supplier may change terms any time without notice | "Please fix the version of the terms in the order form, or give us notice and a right to leave if they change." |
| SLA | 99.9% with service credits, for business-critical | 99.5% with credits | No SLA on a business-critical service | "For a service we depend on we need an availability commitment with credits." |
| Governing law | Germany | Another EU country, or England and Wales for UK suppliers, Delaware or New York for US suppliers | Any other law, or courts with no link to either party | "Our standard is German law. For a US supplier we can agree New York or Delaware." |
| Audit | Right to audit once a year, or their latest SOC 2 Type II / ISO 27001 report | Report only, shared every year | Neither report nor audit for a Tier 3 supplier | "Please send us your current audit report (SOC 2 or ISO) once a year." |
| Publicity | No use of our name or logo without written consent | Logo on a customer list, revocable | Case study or press release without consent | "Please don't use our name or logo without asking us first." |
| Assignment | Neither side without consent, except to a successor | Their side to an affiliate, with notice | They may assign to anyone without notice | "Please tell us if the contract moves to another company." |

## Services only (agencies, consultants, contractors)
See `playbooks/contractors-and-agencies.md`. We contract on our own template.

| Clause | Preferred | Fallback | Walk-away |
|---|---|---|---|
| IP in the work | Passes to us on creation | Passes on payment | Stays with them, or licence only |
| Acceptance | Milestones with written acceptance | Acceptance deemed after 10 working days | Payment before any deliverable |
| Named people | Key people named, replacements with our consent | Replacements with notice | No named people on a Tier 3 project |
| Non-solicit | None | Mutual, only for people on the project, 6 months | One-way, or longer than 12 months |

## NDAs
Handled by `skills/nda-review/`. Mutual, three years at most, no non-solicit
or non-compete, governing law Germany or the other party's EU country.
