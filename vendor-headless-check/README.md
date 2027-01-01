# Vendor headless check

A skill that tells you how much of a software vendor's platform you can run
**headless**: without anyone logging in to the vendor's interface, through its
API or its MCP server.

Give it a vendor name or a link to the docs. It researches the public
documentation and gives you:

- **a headless score** in percent, with the API and the MCP score shown
  separately,
- what you can and can't do without logging in,
- red flags, for example an MCP server that can only search or read,
- what it couldn't check, and how sure the result is,
- a short message to your customer success manager about the gaps.

Having an MCP server is not enough. What counts is what it can actually do.

## How the score works

The AI does the research. A small script does the math, the same way for
every vendor, because math is never done by AI.

1. The AI lists the 5 to 8 main business objects of the product (supplier,
   purchase order, invoice...) and what people do with them in the interface:
   create, read, update, delete, and workflow steps such as approve or send.
2. For every action it checks the API docs and the MCP tool list: `yes`,
   `partial`, `no` or `unknown`, each with a link to the docs page.
3. `scripts/headless_score.py` scores it: yes = 1 point, partial = 0.5,
   no or unknown = 0. Headless = for each action the better of API and MCP.
   Delete is shown but not scored.
4. "Not documented" is not "not possible". The report shows both, a best
   case (if every unknown were a yes) and a certainty level.

It also checks four signals: API sign-in (OAuth or API key), webhooks, whether
the vendor says its own product runs on the public API (the best sign of
all), and whether the docs are public.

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

Some chat tools can't run scripts. Then ask the AI for the two tables only,
paste `actions.csv` into a spreadsheet and add these columns (row 2 shown,
with `api` in column C and `mcp` in column D):

| Column | Formula |
|---|---|
| API points | `=IF(C2="yes",1,IF(C2="partial",0.5,0))` |
| MCP points | `=IF(D2="yes",1,IF(D2="partial",0.5,0))` |
| Headless points | `=MAX(H2,I2)` (the two columns above) |

Leave out the delete rows. Each score is the column's sum divided by the
number of rows.

## Good to know

- It reads public docs only. It doesn't sign up, log in or use your
  credentials, and your contracts and data stay out of it.
- Docs behind a login lower the certainty. That is a finding too: ask the
  vendor for them.
- A gap in the docs may be a gap in the docs, not in the product. That's what
  the message to the customer success manager is for.
