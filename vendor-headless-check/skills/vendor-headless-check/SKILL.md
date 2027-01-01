---
name: vendor-headless-check
description: Research a software vendor's public documentation and score how much of the platform you can run headless, meaning without anyone logging in, through its API and its MCP server. Use when someone names a vendor or pastes a docs link and asks "how headless is it", "can we run it without logging in", "what can their MCP actually do", "is their API good enough", or wants vendor questions before a purchase or renewal.
---

# Vendor headless check

Headless means: every action a person does in the vendor's interface can also
be done without logging in, through the API or through an MCP server. Having
an MCP server is not enough. What counts is what it can actually do.

**The AI never calculates the score.** It researches, fills two tables and
explains. `scripts/headless_score.py` does the math with a fixed formula, the
same for every vendor.

## What you need from the person

1. The vendor's name or a link to its docs.
2. Optional: which product or module they use (many vendors have several).
3. Optional: if they already have the vendor's MCP connected in their AI tool,
   its list of tools. That is the most reliable MCP source there is. If the
   MCP is connected in this conversation, read its tool names yourself, but
   don't call any tool that changes something.

Ask for 1 only. Don't ask for logins, API keys or contracts. Work from public
documentation.

## Step 1: Find the sources

Search the web and open these pages. Write down each URL and whether you could
read it without a login.

| Source | Look for |
|---|---|
| Help center or product docs | What people do in the interface, by menu or topic |
| API reference | Endpoints per object. Is it the full list? |
| API sign-in page | OAuth, API key, or only a user's login |
| Webhooks page | Which events exist, for which objects, signing, retries, set up by API? |
| Getting started, authentication, pagination, rate limits, errors, sandbox pages | The checks in step 4 |
| MCP server page, GitHub repo or connector listing | Official or community, hosted or local, **the list of tools** |
| Developer blog, changelog, engineering posts | Does the vendor say its own product is built on the public API? |

If a page needs a login, note it. Never guess what is behind it.

## Step 2: List the actions people do in the interface

Build the list from the interface side (help center, product docs), **not**
from the API reference. Starting from the API only lists what the API can
already do, and the score would always look good.

1. Pick the **5 to 8 main business objects** of the product, in the order the
   help center shows them (for example supplier, purchase request, purchase
   order, invoice, contract, budget, user). Leave out settings pages nobody
   uses daily.
2. For each object add the four standard actions: `create`, `read`, `update`,
   `delete`. Delete is listed but not scored (it is a bonus).
3. Add the workflow actions the help center describes for that object, using
   the vendor's verb: `approve`, `reject`, `submit`, `send to supplier`,
   `cancel`, `upload document`, `comment`, `match`, `pay`. Only the ones people
   do every week.
4. Aim for 15 to 40 actions. Same rules every time, so two runs on the same
   vendor end up with nearly the same list.

## Step 3: Check each action in the API and in the MCP server

For every action set `api` and `mcp` to one of these, and put the link to the
exact docs page in `api_source` or `mcp_source`:

| Value | Use it when |
|---|---|
| `yes` | The docs show an endpoint or tool that does this action. |
| `partial` | It exists with a limit: only some fields, one sub-type, beta, only on a higher plan, or a person still has to finish it in the interface. Say which in `note`. |
| `no` | The docs say it isn't supported, **or** you are looking at the complete list of endpoints or tools and it isn't there. |
| `unknown` | You couldn't find it, the page needs a login, or the reference doesn't look complete. |

"Not documented" is not the same as "not possible". When in doubt, use
`unknown`, not `no`.

Only the vendor's own reference docs (API reference, MCP tool list) can give a
`yes`. A marketing page, a press release, a third-party connector or a
community MCP package shows that something probably exists: use `partial` and
say where it came from in `note`. If the vendor has no MCP server, every `mcp` is `no` with
the link to where you looked.

For the MCP server, a tool counts only if it does the action. `search_docs` or
`ask_help_center` does not create a purchase order. A tool that only reads
(`list_`, `get_`, `search_`) counts for `read`, nothing else.

## Step 4: Fill the platform signals and checks

Signals (shown in the report, not scored):

| signal | values |
|---|---|
| `api_auth` | `oauth`, `api_key`, `oauth_and_api_key`, `user_login`, `none`, `unknown` |
| `same_api` | `yes` if the vendor says its own product runs on the public API, `partial`, `no`, `unknown` |
| `mcp` | `official_remote`, `official_local`, `official` (hosting not stated), `community`, `none`, `unknown` |

`same_api` is the best sign of all: new features reach the API the day they
ship. It is rarely written down. Look for phrases like "we build on our own
API", "API-first", "the same API our app uses". If you can't find it, it's
`unknown`.

Checks (scored in three parts). Each is `yes`, `partial`, `no`, `unknown`, or
`na` when it can't apply (for example no custom fields exist in the product).
`na` is left out of the part's average. Every `yes`, `partial` and `no` needs
a link, the same as the actions.

| Part (weight) | check | `yes` when the docs show... |
|---|---|---|
| Events (10%) | `webhooks` | Events for most business objects (`partial` = only a few) |
| | `webhook_setup_api` | Webhook endpoints can be created through the API |
| | `webhook_signed` | Deliveries are signed (HMAC or similar) |
| | `webhook_retries` | Failed deliveries are retried |
| Built for automation (20%) | `unattended_auth` | API key, OAuth client credentials or service account: no person has to log in |
| | `scopes` | Keys or clients can be limited to some objects or read-only |
| | `attachments` | Files can be uploaded and downloaded by API |
| | `pagination` | Documented paging (cursor or page) |
| | `filtering` | List filters including "changed since" (`partial` = filters but no "changed since") |
| | `rate_limits` | Published limits and a retry signal (429 with Retry-After) |
| | `custom_fields_inline` | Custom fields set in the same call that creates the record (`no` = extra calls) |
| Developer experience (20%) | `modern_api` | REST/JSON or GraphQL for the scored actions (`partial` = some actions only in SOAP/XML, `no` = SOAP only) |
| | `open_spec` | Downloadable OpenAPI, WSDL or GraphQL schema |
| | `getting_started` | A guide that ends in a first working call |
| | `self_serve_auth` | An admin creates keys in the product, no support ticket (`partial` = vendor must switch it on first) |
| | `sandbox` | A test environment (`partial` = on request, paid, or only a free tier) |
| | `examples` | Request and response examples on the reference pages |
| | `errors` | Error format and codes documented |
| | `ai_readable_docs` | llms.txt, Markdown pages or a docs MCP |
| | `docs_access` | `public`, `partly_login` or `login` |

Fill every check the same way for every vendor: read the actual guide pages
(getting started, authentication, webhooks, pagination, rate limits, errors),
not only an index. Only vendor docs give a `yes`; marketing pages give
`partial` at most.

## Step 5: Run the script

Save the two tables as `actions.csv` and `signals.csv` (format below), then:

```text
python3 scripts/headless_score.py actions.csv signals.csv --out score.md
```

The script checks the tables first (every `yes`, `partial` and `no` needs a
link) and refuses to score until they are right. Add `--include-delete` to
score delete too.

If you can't run code (some chat tools), don't compute the score yourself.
Give the person the two tables and tell them to run the script, or use the
spreadsheet formula in this plugin's `README.md`.

## Step 6: Write the report

Use exactly this order. Plain words, short sentences, no jargon without a
one-line explanation.

1. **One line:** "[Vendor] scores X% overall. About Y% of the work can be
   run headless (API A%, MCP B%), certainty [level]." Then one sentence on
   what that means for a buyer, naming the weakest part.
2. **The score tables** from the script, unchanged: overall, the four parts
   with their "why it matters" line, and coverage in detail. If the MCP's
   tools are not published, say "MCP: unknown", never "0%".
3. **What you can do without logging in:** 3 to 6 bullets, the useful ones
   first.
4. **What still needs a login:** the script's list, in plain words, with the
   reason (not possible vs not documented).
5. **Red flags:** the script's list. Add one only if you can link to it.
   The script looks for: no MCP, an MCP that only searches or only reads, a
   community-only MCP, an MCP whose tools aren't published, an MCP that does
   much less than the API, a read-only API, workflow steps (approve, send,
   pay) that still need a login, no webhooks, no OAuth or API key, API docs
   behind a login, SOAP-only or partly SOAP APIs, custom fields that need
   extra calls, no way to run without a person logging in, unpublished rate
   limits, no test environment, and too many unknowns.
6. **Unknowns:** what you couldn't check and why (login, missing page). Say
   what would raise the certainty, for example "ask for the full API
   reference".
7. **Message to the customer success manager** (below).
8. **Sources:** every link you used.
9. The full tables from the script at the end, for anyone who wants to check.

Never round the script's numbers differently, never add a score of your own,
and never call something "not possible" when the table says `unknown`.

## Message to the customer success manager

Write it short, friendly and specific. Name the actions, not "improve your
API". Ask for dates. Template:

```text
Hi [name],

We want to run more of [product] through our own AI tools and workflows,
without logging in for every step. We checked your public documentation and
found these gaps:

- [action]: [not in the API / not in the MCP server / not documented]
- [max 5 bullets, the ones that matter most]

Could you tell us:
1. Are these possible today in a way we missed? A link is enough.
2. If not, are they on your roadmap, and when?
3. Does your own product use the same API you give customers?
[4. Do you have webhooks for [objects]?]  <- only if missing

Thanks, [name]
```

## Input format

actions.csv (one row per action; quote a note that contains a comma):

```text
object,action,api,mcp,api_source,mcp_source,note
Supplier,create,yes,yes,https://docs.example.com/api/suppliers#create,https://docs.example.com/mcp#tools,
Purchase order,update,partial,no,https://docs.example.com/api/orders#update,https://docs.example.com/mcp#tools,"Only header fields, not lines"
```

signals.csv:

```text
signal,value,source,note
api_auth,oauth_and_api_key,https://docs.example.com/api/auth,
same_api,unknown,,Not mentioned in the docs
mcp,official_remote,https://docs.example.com/mcp,12 tools
docs_access,partly_login,https://docs.example.com/contracts,Contracts docs need a login
webhooks,partial,https://docs.example.com/api/webhooks,Only invoices and purchase orders
webhook_setup_api,no,https://docs.example.com/api/webhooks,Admin screen only
rate_limits,unknown,,Not published
custom_fields_inline,no,https://docs.example.com/api/custom-fields,Needs a second call
...one row for every check in step 4
```

A full made-up example (vendor "Tidemark", not a real company) is in
`example/`: `actions.csv`, `signals.csv`, the script's `score.md` and the
finished `report.md`.

## The formula

Coverage:

- Each action: `yes` = 1 point, `partial` = 0.5, `no` and `unknown` = 0.
- API score = API points / actions scored.
- MCP score = MCP points / actions scored. The report also shows the MCP
  score over only the actions with a documented MCP answer. If no MCP answer
  is documented, the MCP shows as "unknown", not 0%.
- Headless (coverage) = for each action the better of API and MCP, added up,
  / actions scored.
- Best case = the headless score if every `unknown` were a `yes` (MCP unknowns
  don't count when the vendor has no MCP at all). The real answer lies
  between the two.
- Certainty: how far the unknowns could move the headless score (best case
  minus headless). High if 10 points or less, Medium up to 25, Low above. One
  level lower if some docs need a login, or if fewer than 8 actions are listed.

Parts and overall:

- Each check: `yes`/`public` = 1, `partial`/`partly_login` = 0.5,
  `no`/`unknown`/`login` = 0, `na` left out. A part's score = the average of
  its checks.
- Overall = 50% coverage + 20% built for automation + 10% events + 20%
  developer experience, rounded.
- The weights are fixed. Never change them for one vendor.

## Rules

- Public docs only. Don't sign up, log in or use someone's credentials.
- Every finding has a link. No link, no `yes`.
- The person's own contracts, prices and data stay out of the tables.
- Be fair to the vendor: a gap in the docs may be a gap in the docs, not in
  the product. That's what the message to the customer success manager is for.
