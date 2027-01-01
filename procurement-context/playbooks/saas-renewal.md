# SaaS renewal playbook

Owner: Procurement lead · Notice period in the renewal calendar: 90 days

1. 90 days before: pull usage and seats.
2. Under 70% used: cut seats first.
3. Ask for a multi-year price cap.
4. Over 50k EUR: loop in the CFO.

## Detail

### 1. Pull usage (day -90)
- Seats bought vs. active in the last 30 days (admin console or the vendor's API).
- Spend in the last 12 months from the ERP, by script.
- Open support tickets and outages in the last 12 months.

### 2. Right-size (day -80)
- Usage under 70%: cut to active seats plus 10%.
- Unused modules: drop them.
- Ask the budget owner: still needed? Anything cheaper we already own?
  (`references/supplier-master.md`, same category)

### 3. Negotiate (day -60)
- Ask for a price cap: 0% for one year, or max 5% a year on a multi-year deal.
- Trade term for price only if usage is stable.
- Get auto-renewal notice to 60 days or less (`policies/contract-standards.md`).

### 4. Approve (day -30)
- Approver by amount: `policies/approval-logic.md`. Over 50k EUR: the CFO.
- Attach the renewal brief (`skills/renewal-brief/`).

### 5. Close (day -14)
- Signed order form in the contract repository.
- Update the renewal date and notice period in `references/supplier-master.md`.

## Signs it's time to switch
- Price up more than 10% with no new value.
- Two or more major outages in a year.
- The vendor can't be used headless (no API for key actions). See
  `knowledge/vendor-questions.md`.
