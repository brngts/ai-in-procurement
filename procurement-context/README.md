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

| Folder | What goes here | Example |
|---|---|---|
| `CLAUDE.md` | Loaded automatically. Short. Points to everything else. | |
| `policies/` | Rules and limits. Each file links to the live source. | `approval-logic.md` |
| `playbooks/` | How we run a recurring process, step by step. | `saas-renewal.md` |
| `diagrams/` | Process maps in Mermaid. AI reads them, GitHub draws them. | `approval-flow.mmd` |
| `skills/` | Repeatable tasks a person or an agent picks up. | `contract-review/SKILL.md` |
| `references/` | Facts: suppliers, categories, cost centres, systems. | `supplier-master.md` |
| `knowledge/` | What we learned the hard way. | `category-notes.md` |
| `outputs/` | Templates and examples of finished work, as HTML pages. | `examples/rfp-cloud-hosting.html` |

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
