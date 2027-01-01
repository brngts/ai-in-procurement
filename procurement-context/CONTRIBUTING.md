# Changing this repo

Shared context is reviewed like code. Personal experiments stay on your laptop.

1. Create a branch, change the file, open a pull request.
2. Say in one line what changes in practice ("renewal notice from 60 to 90 days").
3. Reviewers are assigned by `.github/CODEOWNERS`:
   - `policies/`: procurement lead, plus Legal for contract standards, the DPO
     for data protection, the AI review group for AI, the CFO for approval limits
   - `playbooks/`: procurement lead
   - `skills/`: finance systems, plus the procurement lead
4. Merge. Claude, n8n agents and Notion sync pick up the new version on the next run.

## Writing rules
- One topic per file. Short sentences. Headings, lists, tables.
- Start each policy with `Source of truth:`, `Owner:` and `Last reviewed:`.
  Link to the live source, don't copy it.
- Numbers that drive decisions live in one place only (`policies/`). Other files
  point there. If you change a number, search the repo for it.
- Skills have a fixed output and at least one worked example.
- A decision that departs from a policy goes into `knowledge/decision-log.md`.
  A decision that changes a policy is a pull request to that policy.
- No real personal data, bank details or contract values of named people.

## Review every quarter
The procurement lead checks: policies past their `Last reviewed` date, open
decisions in the decision log, and lessons learned that should become a rule.
