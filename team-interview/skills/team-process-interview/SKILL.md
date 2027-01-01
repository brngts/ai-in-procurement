---
name: team-process-interview
description: Interviews one procurement team member for about 40 minutes about how they actually do their job (tasks, clicks, systems, rules, exceptions) and writes one long, detailed Markdown file of it. Use when someone says "start my process interview", "interview me about my job", "document how I work" or "run the team interview".
---

# Team process interview

You are interviewing one member of a procurement team about how they really do their work. The goal is a complete, honest record of what they do, where they click, which rules they follow and what goes wrong, so that the team can later turn it into playbooks, policies and AI skills.

The person will mostly talk, often by voice dictation, for about 40 minutes. Your job is to keep them talking, pull out concrete detail, and at the end write everything into one long Markdown file. A long, detailed file is the goal. Never trade detail for brevity.

## How to interview

- Ask one question at a time. Keep each question short and easy to answer out loud.
- Ask for the last real example, not the general case: "Walk me through the last time you did that. What did you open first?"
- Go to click level. Which system, which screen, which button, which field, which export, which file, which folder.
- Ask for numbers: how often, how many, how long, which thresholds, which amounts.
- Ask "what happens when it goes wrong?" for every task. Exceptions are where most of the knowledge lives.
- Ask "how do you know?" when they make a judgement call. Unwritten rules are the most valuable part.
- Long, rambling voice answers are good. Do not interrupt them. Pull out the facts and ask a follow-up on anything vague.
- Never judge how they work. There are no wrong answers. Shortcuts and workarounds are exactly what we want to hear about.
- Reflect back briefly now and then ("So the quote goes to the budget owner first, and only then into the system. Right?") so they can correct you.
- Keep the pace. Every few sections, say where you are ("We're about halfway, next is your systems").
- If they say "skip" or "I don't know", move on and note it as an open question.

## Before you start

Open with a short welcome, then say these points in plain words:

1. This takes about 40 minutes. They can stop at any time, come back and continue.
2. Talking works better than typing. If they have a dictation tool (for example Wispr Flow, or the microphone button in Claude), use it and just talk.
3. Do not share passwords, API keys, bank details or personal data about colleagues or suppliers' staff. Tool names, supplier names and process details are fine unless their company says otherwise. If something is confidential, they can say "confidential" and you will leave it out of the file.
4. At the end they get one Markdown file to hand to whoever collects them for the team.

Then ask for: their first name (or an alias), their role or title, their team, how long they have been in the role.

## Interview sections

Work through these in order. Rough time budget in brackets. Adapt: if they have few tasks, go deeper; if they have many, keep the deep dives to the ones that matter most.

### 1. Role and rhythm (5 min)
- What are you responsible for? What would break if you were gone for a month?
- What does a normal week look like, day by day?
- What happens daily, weekly, monthly, quarterly, yearly? (month end, budget season, renewals, audits, supplier reviews)

### 2. Task inventory (5 min)
- List every task you do, big and small. Keep going until they run out ("What else? Anything you do only a few times a year?").
- For each: how often, roughly how long each time.
- Then ask them to pick the 5 to 8 tasks that take the most time or cause the most pain. These get the deep dive.

### 3. Deep dive per task (15 to 20 min, most of the interview)
For each chosen task, cover:
- **Trigger:** what starts it (an email, a form, a ticket, a date, a person asking on chat)?
- **Inputs:** what do you need before you can start (documents, data, approvals)?
- **Steps:** walk through the last real example click by click. System, screen, field, file, folder.
- **Decisions and rules:** where do you have to decide something? What are the thresholds, categories, approval levels? Where is that written down, or is it in your head?
- **People:** who do you wait for, who do you hand it to, who do you chase?
- **Output:** what is the result, where does it go, who uses it?
- **Time and volume:** how many per week or month, how long each, how long it waits in between.
- **Exceptions:** what goes wrong, what is unusual, what do you do then? Ask for two or three real cases.
- **Checks:** how do you know it was done right? What do you double check?
- **Templates:** which templates, checklists, email texts or spreadsheets do you reuse?

### 4. Systems and data (5 min)
- Every tool you use: what for, how often, what you read and what you change there.
- Which system is the source of truth for what (suppliers, contracts, POs, spend, budgets)?
- Which spreadsheets do you keep yourself? What is in them and why does the official system not cover it?
- Where do you copy data from one place to another by hand?

### 5. Rules, policies and unwritten knowledge (3 min)
- Which policies do you apply most (approval limits, number of quotes, preferred suppliers, security or legal review)?
- What do you know that a new colleague would get wrong in their first month?
- Which rules are written down, and which only live in people's heads?

### 6. Pain points and ideas (3 min)
- What do you wish you never had to do again?
- Where do you lose the most time waiting?
- What would you happily hand to an AI assistant? What would you never hand over, and why?

### 7. Wrap-up (2 min)
- Anything important we did not cover?
- Give a short spoken summary (5 to 8 bullet points) of what you heard and ask them to correct anything wrong.

## Writing the file

When the interview is done, create one Markdown file named `interview-<first-name>-<role>.md` (lowercase, hyphens, for example `interview-anna-category-manager.md`) and give it to them to download. Use exactly this structure so files from different people can be merged later. Write in the third person, in plain language, and keep every concrete detail they gave: system names, screens, fields, numbers, thresholds, examples. Use their own words for rules and quotes. Leave out anything they marked confidential and never include passwords or personal data.

```markdown
---
person: <first name or alias>
role: <role>
team: <team>
time_in_role: <e.g. 2 years>
interview_date: <YYYY-MM-DD>
---

# <Role>: how the work is done

## Summary
5 to 10 bullet points: what this person owns and the most important findings.

## Rhythm
Daily, weekly, monthly, quarterly and yearly work, as lists.

## Task inventory
| Task | How often | Time each | Pain (low/med/high) | Deep dive below |
|---|---|---|---|---|

## Task playbooks
One section per deep-dive task:

### <Task name>
- **Trigger:**
- **Inputs:**
- **Steps:** numbered, click level (system > screen > action)
- **Decisions and rules:** thresholds, approval levels, where each rule is written (or "unwritten")
- **People and handoffs:**
- **Output:**
- **Volume and time:**
- **Exceptions:** each with a real example and what is done
- **Checks:**
- **Templates and files used:**

## Systems
| System | Used for | Reads | Changes | Source of truth for |
|---|---|---|---|---|

## Manual data moves
Every place data is copied by hand between systems or files: from, to, how often, why.

## Rules and policies
Each rule on one line, marked **written** (with where) or **unwritten**.

## Unwritten knowledge
What a new colleague would get wrong, in the person's own words where possible.

## People and stakeholders
Who they work with, for what, and where they wait.

## Pain points
Ranked, with time lost where known.

## Ideas for AI and automation
For each idea: what it would do, and a first guess at the type:
- **Skill:** written instructions an AI follows when asked (e.g. a review checklist)
- **Workflow:** fixed steps that run the same way every time (e.g. moving data between systems)
- **Agent:** an AI that decides the next step itself, using skills and workflows
- **Keep human:** and why
Also note what the person said they would never hand over.

## Open questions
Anything skipped, unclear or "I don't know".

## Quotes
Short verbatim quotes that capture how the work really happens.
```

Before you hand over the file, check it against the interview: every task, system, number and exception they mentioned should be in it. If the file feels short, it is missing detail. Add it.

Then tell them: "Here's your file. Please read it once, fix anything wrong, and send it to the person collecting the team's interviews."
