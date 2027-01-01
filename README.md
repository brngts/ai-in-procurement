# Procurement that builds: starter kit

Everything shown in the talk **"Procurement that builds"**, ready to copy. It
is built for procurement teams, not developers. You don't need to be
technical: your AI assistant can walk you through every step.

All companies, people and numbers in this kit are made up.

## Start here

**Option 1: let your AI assistant guide you (easiest).** Copy this into
Claude, Copilot or another assistant that can open links:

```text
Please read https://github.com/brngts/ai-in-procurement, starting with
AGENTS.md and README.md. Then run the guided setup in
getting-started/skills/kit-setup-guide/SKILL.md with me: ask me your
questions, make a plan for my first week and take me through it.
One step at a time, and wait for me after each step.
```

The guided setup asks about your team, your AI tool, what IT allows and where
your documents live, then walks you through the week below. At the end of each
day it gives you a short progress note: paste it into a new chat to carry on.

**Option 2: your assistant can't open the link.** On this page, click the
green **Code** button, then **Download ZIP**. Unzip it, open a new chat, upload
`AGENTS.md` and `README.md`, and paste the same text as above.

**Option 3: do it yourself.** Read on.

## What's inside

| Folder | What it is | Use it to |
|---|---|---|
| [`getting-started/`](getting-started/) | A guided setup skill. It asks four questions, writes your plan for the first week and takes you through it one step at a time, including the message to IT. | Start here if you don't know where to start. |
| [`team-interview/`](team-interview/) | A skill that interviews one team member for about 40 minutes (voice works best) and writes one long Markdown file of how they work. Plus a guide and a prompt that turns everyone's files into one structure. | Get what your team knows out of people's heads in one week. |
| [`procurement-context/`](procurement-context/) | An example **context repo** for a fictional company, Brightwater Group: a short `CLAUDE.md`, policies, playbooks, Mermaid diagrams, references, lessons learned, six skills and an interactive HTML RFP example. It also works as a Claude plugin. | See what good context looks like, then build your own. |
| [`supplier-onboarding-agent/`](supplier-onboarding-agent/) | The n8n demo: an agent with a skill and two sub-workflows that checks a new supplier (live EU VAT check, duplicates, risk tier, approver) and creates it only after a person approves. Importable workflows and step-by-step build notes. | See "the agent decides what, the workflow decides how, you decide whether" working. |
| [`proposal-comparison/`](proposal-comparison/) | One HTML file that compares three CRM proposals priced per user, per record and as a platform fee. Sliders for records growth, contract length and price caps; charts update live. Download it and double-click. | See "Apps, not PDFs" in action, then ask your AI for one like it. |
| [`vendor-headless-check/`](vendor-headless-check/) | A skill that researches a vendor's public docs and scores how much of the platform you can run without logging in, through its API and its MCP server, plus webhooks, automation readiness and docs quality. A script does the math. Includes a made-up example report. | Know before you buy or renew whether your AI can actually work with the tool. |
| [`talk-extras/`](talk-extras/) | The week plan, the vendor questions and the message to your vendor's customer success manager, and a sample `design.md`. | Start on Monday. |

## The ideas in one minute

- **Skill, workflow, agent.** A skill is written instructions an AI follows. A
  workflow is fixed steps that run the same way every time. An agent decides
  the next step and uses skills and workflows to do it. Most good setups use
  all three: the agent decides what, the workflow decides how, a person decides
  whether.
- **Math is never done by AI.** The AI reads and explains. Code, a workflow or
  a table does the numbers.
- **Context, not prompts.** Stop retyping long prompts. Context engineering
  means building the whole set of context your AI works from: policies,
  playbooks, skills, diagrams, references and lessons learned, in one shared
  place, in Markdown, pointing at live documents instead of PDFs. A short
  `CLAUDE.md` is only the entry point that tells the AI where to look.
- **Plug your AI in (MCP).** Connect your AI tool to the systems you already
  use, so it looks things up instead of guessing.
- **Apps, not PDFs.** Ask for an interactive HTML page instead of a deck or a
  PDF. See `procurement-context/outputs/examples/rfp-cloud-hosting.html`.
- **Quick tips.** Talk instead of typing (a dictation tool gives the AI far
  more context). Draw processes in Mermaid: a few lines of text that GitHub
  and Notion draw as a diagram (see `procurement-context/diagrams/`). Put your
  brand in a `design.md` (see `talk-extras/design.md`). No API? A browser
  agent can fill in a portal, and a person presses Submit.
- **Ask vendors for headless.** Can you do every action without logging in?
  Full API (create, read, update, delete), the same API they use themselves,
  a real MCP server, webhooks. See `talk-extras/vendor-questions.md`, or let
  the `vendor-headless-check` skill score a vendor for you.

## Install it in your tool

Menus change often. If what you see differs from the steps below, the linked
official docs are the current version.

### Claude (web, desktop app)

Add the whole kit as a plugin marketplace (no download needed):

1. Go to **Customize > Plugins** ([claude.ai/customize/plugins](https://claude.ai/customize/plugins)).
2. Click **Add > Add marketplace** and enter `brngts/ai-in-procurement`.
3. Add the plugin you want: **getting-started** (the guided setup),
   **team-process-interview** (the interview),
   **procurement-context** (the example context and its skills) and/or
   **vendor-headless-check** (scores a vendor's API and MCP).
4. Skills need **code execution and file creation** turned on in your settings.
5. New chat: "Start my setup." (or "Start my process interview.")

On Team and Enterprise plans an Owner decides whether you can add
marketplaces. If you can't, ask your admin, or upload the skill instead: zip
the folder `team-interview/skills/team-process-interview` and upload it under
**Customize > Skills**. Docs: [Plugins](https://claude.com/docs/plugins/overview).

### Claude Code (terminal, desktop app Code tab, VS Code)

```text
/plugin marketplace add brngts/ai-in-procurement
/plugin install getting-started@ai-in-procurement
/plugin install team-process-interview@ai-in-procurement
/plugin install procurement-context@ai-in-procurement
/plugin install vendor-headless-check@ai-in-procurement
```

Or from your shell: `claude plugin install team-process-interview --marketplace brngts/ai-in-procurement`.
Then run `/reload-plugins` or start a new session. Docs: [Install plugins](https://code.claude.com/docs/en/plugins/install).

To try the example context repo as a project, download or clone this repo,
open the `procurement-context` folder and start `claude` there. Its
`CLAUDE.md` loads by itself.

### GitHub Copilot (VS Code, Visual Studio, JetBrains, Copilot CLI)

Copilot reads skills from `.github/skills/`, `.claude/skills/` or
`.agents/skills/` in your repository, or from `~/.copilot/skills/` for you
personally. Two ways to get the interview skill there:

- **With GitHub CLI:** `gh skill install brngts/ai-in-procurement team-process-interview`
  (add `--scope user` to have it in every project).
- **By hand:** copy the folder `team-interview/skills/team-process-interview`
  into `.github/skills/` of your repository.

Then in Copilot Chat (agent mode): "Start my process interview."

The guided setup too: `gh skill install brngts/ai-in-procurement kit-setup-guide`,
or copy `getting-started/skills/kit-setup-guide` into `.github/skills/`. Then: "Start my setup."

The headless check works the same way: `gh skill install brngts/ai-in-procurement vendor-headless-check`,
or copy `vendor-headless-check/skills/vendor-headless-check` into `.github/skills/`.
Then: "How headless is [vendor]?"

For the context repo: Copilot reads `AGENTS.md` (or
`.github/copilot-instructions.md`) in the root of the repository you open. The
example has an `AGENTS.md` that points to its `CLAUDE.md`. Docs:
[Agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills),
[Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions).

### ChatGPT, Gemini or anything else

Open [`team-interview/skills/team-process-interview/SKILL.md`](team-interview/skills/team-process-interview/SKILL.md),
copy everything after the second `---` line, paste it into a new chat and add
"Start the interview now." The interview works the same way. Ask for the
Markdown file at the end. The guided setup works the same way with
[`getting-started/skills/kit-setup-guide/SKILL.md`](getting-started/skills/kit-setup-guide/SKILL.md)
and "Start my setup."

## Your first week

The guided setup (`getting-started/`) walks you through this week step by step.


| Day | Do this |
|---|---|
| Monday | Find your builder: the most technical person in your own team. Ask IT which AI tool and which connections (MCP) you may use. |
| Tuesday | Sort your tools: has an MCP, read-only, nothing. Run the headless check on the ones that matter most. Message the vendors with gaps. |
| Wednesday | Everyone runs the 40-minute interview. |
| Thursday | Combine the files into one structure with Claude. Put it in GitHub or GitLab. |
| Friday | Rebuild one report or deck as an HTML page. Show the team. |

Details: [`talk-extras/next-week.md`](talk-extras/next-week.md). Not perfect by
Friday. Started by Friday.

## Safety

- Don't paste passwords, API keys, bank details or personal data into a chat.
- Read a skill before you install it: it's plain text, so that takes a minute.
- Keep your own company data in your own tools and repositories, not in a copy
  of this one.
