# From 10 heads to one repo: the team interview kit

A simple way for a procurement team to get everything it knows out of people's heads and into a shape that AI can use: playbooks, policies and skills in one shared place.

It takes about 40 minutes per person and one afternoon for whoever puts it together.

## Step 0: Find your builder

Pick one person in your team who will run this and own the result. Usually that's the most technically curious person, the one most likely to build things. Don't wait for IT: they will do IT work, and procurement is rarely their priority. A classic systems admin role (ERP, AP) is also not the same as someone who builds new processes and agents. Find your builder first.

## Step 1: Everyone runs the interview (40 min each)

1. Everyone installs the skill once. The steps for Claude, Claude Code, GitHub Copilot and other assistants are in the [main README](../README.md#install-it-in-your-tool). In Claude, the quickest way is **Customize > Plugins > Add > Add marketplace** with `brngts/ai-in-procurement`, then add **team-process-interview**. On Team and Enterprise plans the builder can share it with the team so nobody has to install it themselves. Skills need **code execution and file creation** turned on in settings.
2. Each team member opens a new chat and types: **"Start my process interview."**
3. They talk for about 40 minutes. Voice works best: turn on a dictation tool such as Wispr Flow (or the microphone in Claude) and just talk, the way you'd explain your job to a new colleague.
4. At the end Claude gives them one long Markdown file, for example `interview-anna-category-manager.md`. They read it once, fix anything wrong, and send it to the builder.

No skills in your tool? Open [`skills/team-process-interview/SKILL.md`](skills/team-process-interview/SKILL.md), copy everything after the second `---` line, paste it into a new chat and add "Start the interview now."

**Tip:** Long is good. A file of 10 to 20 pages per person is normal and useful.

## Step 2: The builder combines the files

10 people give you 10 files. Open a new chat in Claude, attach all of them, and paste the prompt below.

It won't be perfect. It will be a really good start.

```text
You are helping our procurement team turn what we know into a shared knowledge base that both people and AI assistants can use.

Attached are interview files, one per team member. Each describes how that person does their work: tasks, steps, systems, rules, exceptions, pain points and ideas.

Work in two rounds.

ROUND 1: PROPOSAL (do not write any files yet)
Read every file fully, then give me:

1. Process map: every process you found, grouped by area (for example intake, sourcing, supplier onboarding, contract review, POs, invoices, renewals, spend reporting). For each: who does it, how often, rough time per month across the team.
2. Overlaps and conflicts: where two or more people do the same task differently, or state different rules (approval limits, number of quotes, who signs). Quote each side and name the person. These need a team decision, do not resolve them yourself.
3. Proposed folder structure for a Git repository, as a tree, along these lines:
   - CLAUDE.md: short, always-loaded overview of the team, its systems, and pointers to everything else
   - policies/: one file per rule set (approval limits, quotes, preferred suppliers, reviews)
   - playbooks/: one file per process, step by step, with exceptions
   - skills/: one folder per candidate AI skill, each with a SKILL.md
   - references/: systems, glossary, stakeholders, templates
   - diagrams/: Mermaid flowcharts for the main processes
   Adapt it to what you actually found. Keep file names short and lowercase.
4. Candidate skills, workflows and agents: a table with name, what it does, type (skill = instructions an AI follows; workflow = fixed steps that run the same way every time; agent = AI that decides the next step using skills and workflows; keep human), time saved per month, difficulty (low/med/high), and which interviews it comes from. Sort by value for effort. Mark the top 3 to start with.
5. Gaps: processes or rules that are mentioned but not explained well enough to write down, and who to ask.

Stop after round 1 and wait for my feedback.

ROUND 2: WRITE THE FILES (only when I say go)
Create every file in the agreed structure as Markdown, with the full content, not placeholders. Keep the concrete details from the interviews: systems, steps, thresholds, examples. Where the team has an open conflict, write both versions and mark it "TO DECIDE". Never include passwords or personal data. At the end, list every file you created and give me a zip.
```

## Step 3: Put it in GitHub (or GitLab)

1. Go through the conflicts list with the team and decide each one. This is the most valuable meeting you'll have this quarter.
2. Put the files in a Git repository (GitHub or GitLab). From now on every change is a pull request that someone reviews, so the knowledge stays current and you can see who changed what.
3. Connect the repo to Claude (or your AI tool of choice) so everyone's assistant reads the same policies and playbooks.
4. Build your first skill from the top 3 list, then the next one.

## What to tell your team

- This is not a performance review. We're writing down how work really happens, shortcuts included.
- Don't share passwords, bank details or personal data. Say "confidential" and it stays out of the file.
- Everyone's file gets read before it goes anywhere.
