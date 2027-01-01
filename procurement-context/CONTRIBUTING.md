# Changing this repo

Shared context is reviewed like code. Personal experiments stay on your laptop.

1. Create a branch, change the file, open a pull request.
2. Say in one line what changes in practice ("renewal notice from 60 to 90 days").
3. Reviewers are assigned by `.github/CODEOWNERS`:
   - `policies/` and `playbooks/`: procurement lead, plus Legal for contract rules
   - `skills/`: finance systems, plus the procurement lead
4. Merge. Claude, n8n agents and Notion sync pick up the new version on the next run.

## Writing rules
- One topic per file. Short sentences. Headings, lists, tables.
- Link to live sources, don't copy them. Add `Source:` and `Owner:` at the top.
- Numbers that drive decisions live in one place only (`policies/`). Other files
  point there.
- No real personal data, bank details or contract values of named people.
