# Do all of this next week

One small step a day. Not perfect by Friday. Started by Friday.

## Monday: find your builder

Pick one person in your own team who will run this and own the result: the most
technically curious one, the one most likely to build things. Don't wait for
IT. They have their own priorities, and procurement is rarely one of them. A
classic systems admin role (ERP, P2P) is valuable, but it's a different job
from building new processes and agents.

Then ask IT two questions:
- Which AI tool are we allowed to use (Claude, Copilot, something else)?
- Which connections (MCP connectors) may we turn on?

## Tuesday: check your vendors

List every tool in your stack and sort it into three piles:

| Has an MCP | Read-only | No MCP |
|---|---|---|
| Connect it this week | Fine for now, better than nothing | Message the vendor (below) |

For every tool in the last pile, or with API docs nobody understands, write to
your customer success manager:

> Can we run your platform headless? We want to work through our AI, not log
> in all the time. Is an MCP server on your roadmap, and when?

Red flag: they have no plans. The full list of questions is in
[`vendor-questions.md`](vendor-questions.md). To see what a vendor's API and
MCP can actually do, run the
[`vendor-headless-check`](../vendor-headless-check/) skill: it gives a score
and writes that message for you.

## Wednesday: everyone talks to Claude

Every team member runs the 40-minute interview from
[`team-interview/`](../team-interview/). Voice works best: use a dictation tool
and just talk, the way you'd explain your job to a new colleague. Each person
ends up with one long Markdown file.

## Thursday: build the structure

The builder puts all the files into one chat with the combine prompt from
[`team-interview/README.md`](../team-interview/README.md). Claude proposes a
structure: playbooks, policies, skills, open conflicts. Decide the conflicts as
a team, then put the files into GitHub or GitLab. Use
[`procurement-context/`](../procurement-context/) as the example of where you
are heading.

## Friday: ship one app

Take one report or deck you make every month and ask your AI to rebuild it as
one interactive HTML page. Use a [`design.md`](design.md) so it's on brand, and
point it at live data so it's never out of date. Show it to your team.
Example: [`rfp-cloud-hosting.html`](../procurement-context/outputs/examples/rfp-cloud-hosting.html)
(download it and open it in a browser, then move the weights).
