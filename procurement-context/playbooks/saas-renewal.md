# SaaS renewal playbook

Owner: Procurement lead · Notice period in the renewal calendar: 90 days
Automated in parts by `skills/renewal-brief/`

1. 90 days before: pull usage and seats.
2. Under 70% used: cut seats first.
3. Ask for a multi-year price cap.
4. Over 50k EUR: loop in the CFO.

## Detail

### 1. Pull usage (day -90)
- Seats bought vs. active in the last 30 days (admin console or the vendor's API).
- Spend in the last 12 months from the ERP, by script. For usage-based
  contracts: committed volume vs. actual, month by month.
- Open support tickets and outages in the last 12 months.
- Did anything change? New AI features switched on, new teams using it, new
  data in it. Any yes: re-run the tier (`policies/supplier-risk-tiers.md`) and
  the eight AI questions (`policies/ai-tools.md`).
- Have the terms changed since we signed? Compare the URL terms today with the
  PDF in the contract repository.

### 2. Right-size (day -80)
- Usage under 70%: cut to active seats plus 10%.
- Unused modules: drop them.
- Usage-based: reset the commitment to 12-month actuals, not the forecast we
  had a year ago.
- Ask the budget owner: still needed? Anything cheaper we already own?
  (`references/supplier-master.md`, same category)

### 3. Negotiate (day -60)
- Ask for a price cap: 0% for one year, or max 5% a year on a multi-year deal.
- Trade term for price only if usage is stable for 6 months or more.
- Get auto-renewal notice to 60 days or less (`policies/contract-standards.md`).
- Price up more than 5%: ask for the reason in writing and what's new for it.

### 4. Approve (day -30)
- Approver by the new 12-month value: `policies/approval-logic.md`. Over
  50k EUR: the CFO.
- Attach the renewal brief (`skills/renewal-brief/`).

### 5. Close (day -14)
- Signed order form in the contract repository.
- Update the renewal date and notice period in `references/supplier-master.md`.

## Decision: renew, shrink, renegotiate or exit

| Situation | Recommendation |
|---|---|
| Used above 70%, price flat, no issues | Renew as is |
| Used under 70% | Renew smaller |
| Price up more than 5%, or terms got worse | Renegotiate |
| Two or more major outages, or a cheaper tool we already own covers it | Exit, give notice now |

## Signs it's time to switch
- Price up more than 10% with no new value.
- Two or more major outages in a year.
- The vendor can't be used headless (no API for key actions). See
  `knowledge/vendor-questions.md`.
