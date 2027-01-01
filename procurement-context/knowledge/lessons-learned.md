# Lessons learned

| Date | What happened | What we changed |
|---|---|---|
| 2026-11 | A renewal auto-renewed because notice was 60 days and we started at 45. | Renewal playbook now starts at 90 days. |
| 2026-09 | Bank details changed by email, nearly paid a fake account. | Call-back rule in the onboarding playbook. |
| 2026-06 | Three buyers used three different CFO limits in their prompts. | Limits live in one file, policies/approval-logic.md. |
| 2026-04 | An AI summary added up spend wrong in a supplier review. | Numbers come from scripts or workflows only (CLAUDE.md rule 2). |
