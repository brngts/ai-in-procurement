# Outputs

Finished work the AI produces: briefs, reviews, summaries, comparisons.

## Rules
- **A link, not an attachment.** Anything people read together (a meeting,
  a review, a decision) is one HTML page. A PDF is frozen the moment you send it.
- **Numbers from a script or workflow.** The page shows them. It doesn't compute
  them in the model's head. Interactive pages may recalculate from the data they
  were given (like moving RFP weights), in code.
- **Say where each number came from**, with the date, and what wasn't checked.
- **Fixed structure.** Each skill defines its output. Same headings every time,
  so people know where to look.
- Short texts for Slack or email stay plain text.

## Templates
- `templates/renewal-brief.md`: one page per renewal (skills/renewal-brief)
- `templates/onboarding-summary.md`: reply after onboarding checks (skills/supplier-onboarding)
- `templates/negotiation-brief.md`: one page before a negotiation (playbooks/negotiation-prep)
- Contract and AI reviews: the structure is in the skill itself (skills/contract-review, skills/ai-tool-review)

## Examples
- `examples/rfp-cloud-hosting.html`: RFP comparison with weights you can move
- `examples/2027-01-acme-onboarding-summary.md`: onboarding summary for Acme GmbH
- `examples/2027-01-brightline-data-renewal-brief.md`: renewal brief, renew smaller
- `examples/2027-01-wrenfield-ai-review.md`: AI tool review with open questions
- `skills/contract-review/examples/northwind-cloud-order-form.md`: contract review, Tier 3
