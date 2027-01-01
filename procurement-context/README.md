# procurement-context

A context repository for a procurement team: everything an AI assistant needs
to know about how the team works, in one place, in plain Markdown.

This is a **demo** for the talk "Procurement that builds". The company
(Brightwater Group), suppliers, people and numbers are made up. Copy the
structure, replace the content with your own.

## Why a repo and not a long prompt

A long prompt gets copied, tweaked and pasted again by every buyer, and nobody
knows which version the AI saw. Here the context is the whole repo: policies,
playbooks, diagrams, skills, references and lessons learned, shared and
reviewed. That whole set is the context engineering, not any single file.
`CLAUDE.md` is just the entry point: the AI always loads it, and it only says
where things live. For each task the AI then opens just the files it needs: a renewal question opens the renewal playbook and the approval
logic, a contract review opens the contract-review skill. Everything else stays
closed, so the context stays small and current.

## What's inside

| Folder | What goes here | Start with |
|---|---|---|
| `CLAUDE.md` | Loaded automatically. Short. Says where things live and six rules. | |
| `policies/` | Rules, limits and positions. The only place numbers live. | `approval-logic.md`, `contract-standards.md` |
| `playbooks/` | How a recurring process runs, step by step. | `intake-to-signature.md`, `saas-renewal.md` |
| `diagrams/` | Process maps in Mermaid. AI reads them, GitHub draws them. | `review-routing.mmd` |
| `skills/` | Repeatable tasks with checks, decision tables and a fixed output. | `contract-review/SKILL.md` |
| `references/` | Facts: suppliers, categories, review owners, systems. | `supplier-master.md` |
| `knowledge/` | Decisions and lessons. What we learned the hard way. | `decision-log.md` |
| `outputs/` | Templates and worked examples of finished work. | `examples/` |

## How the pieces fit

One request, followed through the repo:

1. **Intake.** `skills/intake-triage` reads the request, checks it against
   `policies/purchasing-policy.md` and names the tier from
   `policies/supplier-risk-tiers.md`.
2. **Routing.** `policies/approval-logic.md` says who approves (by amount) and
   which reviews run (by risk and topic). `diagrams/review-routing.mmd` draws it.
   `references/review-owners.md` says who does each review and how fast.
3. **Reviews.** Security, privacy (`policies/data-protection.md`), AI
   (`policies/ai-tools.md`, `skills/ai-tool-review`) and contract
   (`policies/contract-standards.md`, `skills/contract-review`) run in parallel.
   Each clause has a preferred position, a fallback, a walk-away point and
   wording to send back.
4. **Send-back and signature.** One consolidated message to the supplier
   (`playbooks/intake-to-signature.md`). Anything accepted past a fallback goes
   into `knowledge/decision-log.md`.
5. **Renewal.** `skills/renewal-brief` starts 90 days before the notice date and
   checks what changed since signature.

Every skill has a worked example, so you can see what good output looks like
before you run it: `skills/contract-review/examples/` and `outputs/examples/`.

## Things to try

- "Review this order form." (paste one, or use the Northwind example)
- "We want to buy an AI meeting-notes tool for Sales. What do we need?"
- "Brightline Data renews in March. Should we renew?"
- "Who approves a 40,000 EUR agency contract with customer data?"
- "The supplier refuses our liability cap. What can I accept?"

## How to use it

**Claude Code (local).** Open the folder and start `claude`. `CLAUDE.md` loads
by itself. To use the skills, install the folder as a plugin:
`/plugin marketplace add ./` then `/plugin install procurement-context`.

**Claude (web or desktop).** Add `brngts/ai-in-procurement` under
**Customize > Plugins > Add > Add marketplace** and add **procurement-context**
for the skills. For the rest, create a Project, paste `CLAUDE.md` into the
project instructions and add the folders you need as project knowledge.

**GitHub Copilot.** Open this folder as its own repository in VS Code.
Copilot reads `AGENTS.md`, which points to `CLAUDE.md`. Copy the skill folders
into `.github/skills/` to use them in Copilot agent mode.

**n8n agents.** Point the agent's system message at `CLAUDE.md` and give it a
tool that reads files from this repo (GitHub node). The skills'
"Workflows this skill calls" sections name the sub-workflows.

**For the whole company.** Push it to GitHub or GitLab. Changes go through a
pull request, Legal and the procurement lead review (see `.github/CODEOWNERS`),
and on merge everyone gets the new version. See `CONTRIBUTING.md`.

## Start your own in a week

1. Copy this structure. Delete the example content.
2. Write `CLAUDE.md` in ten lines.
3. For each policy, write a short `.md` that links to the live page (Notion,
   Google Docs, Confluence). Don't paste PDFs.
4. Turn the one task your team repeats most into a skill.
5. Put it in GitHub and let the team change it through pull requests.
6. Keep a decision log from day one. Every exception, one line, with who decided.
