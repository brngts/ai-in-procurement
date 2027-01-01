# Vendor headless check

A skill that tells you how much of a software vendor's platform you can run
**headless**: without anyone logging in to the vendor's interface, through its
API or its MCP server.

Give it a vendor name or a link to the docs. It researches the public
documentation and gives you:

- **an overall score** in percent, built from four named parts: coverage
  (can each step be done without logging in), built for automation, events
  (webhooks) and developer experience,
- the API and the MCP coverage shown separately,
- what you can and can't do without logging in,
- red flags, for example an MCP server that can only search or read,
- what it couldn't check, and how sure the result is,
- a short message to your customer success manager about the gaps.

Having an MCP server is not enough. What counts is what it can actually do.

## How the score works

The AI does the research. A small script does the math, the same way for
every vendor, because math is never done by AI.

1. The AI first finds out what kind of tool it is and what people use it
   for. That decides what to expect: admin and setup work (users, API keys,
   billing, settings) belongs on the API only, not on the MCP, and a check
   that can't apply to this kind of tool (say, platform webhooks for an
   automation platform) is left out, with the reason written down.
2. The AI lists the 5 to 8 main business objects of the product (supplier,
   purchase order, invoice...) and what people do with them in the interface:
   create, read, update, delete, and workflow steps such as approve or send.
3. For every action it checks the API docs and the MCP tool list: `yes`,
   `partial`, `no` or `unknown`, each with a link to the docs page.
4. `scripts/headless_score.py` scores it: yes = 1 point, partial = 0.5,
   no or unknown = 0. Headless = for each action the better of API and MCP.
   Delete is shown but not scored.
5. "Not documented" is not "not possible". The report shows both, a best
   case (if every unknown were a yes) and a certainty level.

6. An MCP server whose tools are not published shows as "unknown", not 0%.

Coverage is half of the overall score. The other half comes from short
yes/partly/no checks, each with a link:

| Part | Weight | Why it matters | What it checks |
|---|---|---|---|
| Coverage | 50% | Decides whether each step can be done without logging in at all. | The action list above |
| Built for automation | 20% | Decides whether a robot can run unattended, safely, on real volumes. | Works without a person logging in, scoped access, file uploads, pagination, filters incl. "changed since", published rate limits, custom fields in the same call |
| Events | 10% | The vendor tells your systems the moment something happens, instead of your side asking every few hours. | Webhooks for the main objects, set up by API, signed, retried |
| Developer experience | 20% | Decides how many days it takes to build and how often it breaks. | REST/JSON or GraphQL (not SOAP), downloadable spec, getting-started guide, API keys without a ticket, test environment, examples, error codes, docs an AI can read, public docs |

The weights are fixed in the script. Don't change them to make a vendor look
better or worse; if you change them, change them for every vendor.

It also shows the API sign-in method and whether the vendor says its own
product runs on the public API (the best sign of all).

A made-up example (vendor "Tidemark") is in
[`skills/vendor-headless-check/example/`](skills/vendor-headless-check/example/):
start with `report.md`.

## Install

Same as the rest of the kit (see the main [README](../README.md)):

- **Claude (web, desktop):** Customize > Plugins > Add > Add marketplace
  `brngts/ai-in-procurement`, then add **vendor-headless-check**. Code
  execution must be on, because the skill runs the script.
- **Claude Code:** `/plugin install vendor-headless-check@ai-in-procurement`
- **GitHub Copilot:** `gh skill install brngts/ai-in-procurement vendor-headless-check`,
  or copy `skills/vendor-headless-check` into `.github/skills/`.

Then: "How headless is [vendor]?" or "Run a headless check on [docs link]."

## No code execution?

Some chat tools can't run scripts. Then ask the AI for the two tables only
and do the math in a spreadsheet.

**Coverage.** Paste `actions.csv` into a sheet and add these columns (row 2
shown, with `api` in column C and `mcp` in column D):

| Column | Formula |
|---|---|
| API points | `=IF(C2="yes",1,IF(C2="partial",0.5,0))` |
| MCP points | `=IF(D2="yes",1,IF(D2="partial",0.5,0))` |
| Headless points | `=MAX(H2,I2)` (the two columns above) |

Leave out the delete rows. Each coverage score is the column's sum divided by
the number of rows.

**Parts.** Paste `signals.csv` into a second sheet (value in column B) and
add a points column: `=IF(B2="yes",1,IF(B2="partial",0.5,IF(B2="na","",0)))`.
For `docs_access` use public = 1, partly_login = 0.5, login = 0. Each part's
score is the average of its checks' points, skipping empty cells (the
checks per part are listed in `SKILL.md`, step 4).

**Overall** = 0.5 × coverage + 0.2 × automation + 0.1 × events + 0.2 ×
developer experience, rounded. If a whole part doesn't apply, drop it and
divide by the weights that are left (for example without events: divide by
0.9).

In the coverage sheet, leave rows with `expected` = `none` out of all three
scores, and rows with `expected` = `api` out of the MCP score.

## Good to know

- It reads public docs only. It doesn't sign up, log in or use your
  credentials, and your contracts and data stay out of it.
- Docs behind a login lower the certainty. That is a finding too: ask the
  vendor for them.
- A gap in the docs may be a gap in the docs, not in the product. That's what
  the message to the customer success manager is for.
