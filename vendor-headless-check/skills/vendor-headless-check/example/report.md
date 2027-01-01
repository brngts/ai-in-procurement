# Tidemark: headless check

> Made-up example. Tidemark is not a real company and the links go to
> example.com. It shows what the skill's report looks like.

**Tidemark scores 64% overall. About 70% of the work can be run headless
(API 67%, MCP 33%), certainty low.** Most daily work can be done through the
API, but approvals still need someone to log in, the MCP server does a third of what the API can, and webhooks are the weakest part (38%).

## What the tool is for

- **Kind of tool:** Procure-to-pay suite.
- **What people use it for:** employees request purchases; procurement
  approves, orders and pays suppliers.
- **Expected on the API only, not on the MCP:** creating, reading and updating
  users. That is admin work, not something an AI assistant needs day to day.

## Score

| Part | Score | Weight | Why it matters |
|---|---|---|---|
| **Overall** | **64%** | | |
| Coverage (headless: API or MCP) | 70% | 50% | Decides whether each step can be done without logging in at all. |
| Events (webhooks) | 38% | 10% | The vendor tells your systems the moment something happens, instead of your side asking every few hours. |
| Built for automation | 57% | 20% | Decides whether a robot can run unattended, safely, on real volumes. |
| Developer experience | 67% | 20% | Decides how many days it takes to build and how often it breaks. |

| Coverage in detail | Score | Not documented |
|---|---|---|
| Through the API | 67% | 4 of 27 actions |
| Through the MCP server | 33% | 0 of 24 actions |
| Best case, if every unknown is a yes | 81% | |
| Certainty | Low | |

Certainty is low because the contracts docs need a customer login, and the
unknowns could move the coverage score by 11 points.

## What helps and what hurts beyond coverage

- **Helps:** OAuth client credentials, so an automation runs without a person
  logging in. File uploads, cursor pagination, an OpenAPI file, a quickstart
  and documented error codes.
- **Hurts:** webhooks only for invoices and purchase orders, and they can only
  be set up in the admin screen. Custom fields need a second call after the
  record is created. Rate limits are not published. Support has to switch on
  API access, and the test environment is on request.

## What you can do without logging in

- Create, read and update suppliers, purchase requests and invoices through
  the API.
- Create, read and cancel purchase orders through the API (update covers
  header fields only, not lines).
- Ask your AI tool through the MCP server to create suppliers and purchase
  requests, and to look up orders, invoices, budgets and contracts.
- Create and update users through the API (SCIM).
- Get an event when an invoice or purchase order changes (webhooks).

## What still needs a login

- **Approve or reject a purchase request, approve an invoice.** Not possible:
  the API docs say approvals are only in the interface or the mobile app.
- **Change a budget.** Not possible: budgets are read-only in the API.
- **Send a purchase order to the supplier.** Not documented.
- **Create or change a contract.** Not documented (the docs need a login).

## Red flags

- Approvals need a login. That is the step you most want an agent or a
  Slack message to handle.
- The MCP server does much less than the API (33% vs 67%): it has no update,
  approve or send tools.
- Webhooks cover invoices and purchase orders only, not suppliers or requests.
- Custom fields need extra API calls after the record is created.
- Rate limits are not published. Bulk jobs may be cut off without warning.

## Unknowns

- Contracts: the module's docs need a customer login. Ask for the API
  reference for contracts.
- Sending a purchase order to the supplier: not in the API reference.
- Whether Tidemark's own app runs on its public API: not mentioned anywhere.

## Message to the customer success manager

```text
Hi Sam,

We want to run more of Tidemark through our own AI tools and workflows,
without logging in for every step. We checked your public documentation and
found these gaps:

- Approving and rejecting purchase requests and invoices: not in the API or
  the MCP server
- Sending a purchase order to the supplier: not documented
- Contracts: the API docs need a login, so we couldn't check them
- MCP server: no tools to update records or approve
- Webhooks: only for invoices and purchase orders
- Custom fields: need a second call after the record is created

Could you tell us:
1. Are these possible today in a way we missed? A link is enough.
2. If not, are they on your roadmap, and when?
3. Does your own product use the same API you give customers?
4. Do you have webhooks for suppliers and purchase requests?
5. What are the API rate limits?

Thanks, Alex
```

## Sources

- API reference: https://docs.example.com/api
- API sign-in: https://docs.example.com/api/auth
- Approvals: https://docs.example.com/api/approvals
- Webhooks: https://docs.example.com/api/webhooks
- Custom fields: https://docs.example.com/api/custom-fields
- Quickstart, pagination, errors: https://docs.example.com/api/quickstart,
  https://docs.example.com/api/pagination, https://docs.example.com/api/errors
- MCP server and tool list: https://docs.example.com/mcp
- Contracts (needs login): https://docs.example.com/contracts

## Full tables

The script's full output is in [`score.md`](score.md).
