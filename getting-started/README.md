# Getting started: guided setup

A skill that takes you from "I saw the talk" to "my team has started" in about
a week. Your AI assistant asks four questions, writes your plan and goes
through it with you one step at a time.

1. **Questions:** your role and team size, your AI tool, what IT allows, where
   your documents live.
2. **Your plan:** the week from [`talk-extras/next-week.md`](../talk-extras/next-week.md),
   adjusted to your answers (for example a team of two, or no GitHub).
3. **Step by step:** Monday builder and IT message, Tuesday vendors, Wednesday
   interviews, Thursday structure, Friday one app. Each step says how you know
   it worked.
4. **Progress note:** at the end of each day you get a short block. Paste it
   into a new chat with "Continue my setup" to carry on.

## Use it

- **Claude:** add the marketplace `brngts/ai-in-procurement` and the
  **getting-started** plugin (see the main [README](../README.md)), then in a new
  chat: "Start my setup."
- **Claude Code:** `/plugin install getting-started@ai-in-procurement`.
- **Copilot:** copy `skills/kit-setup-guide` into `.github/skills/`.
- **Any other assistant:** paste the text of
  [`skills/kit-setup-guide/SKILL.md`](skills/kit-setup-guide/SKILL.md) after the
  second `---` line into a new chat and add "Start my setup."

This is about setting up the kit for you and your team. Onboarding a new
supplier is a different thing: see [`supplier-onboarding-agent/`](../supplier-onboarding-agent/).
