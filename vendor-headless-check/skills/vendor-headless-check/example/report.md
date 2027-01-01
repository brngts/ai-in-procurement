# Tidemark: headless check

> Made-up example. Tidemark is not a real company and the links go to
> example.com. It shows what the skill's report looks like.

**Tidemark can be run about 70% headless (API 67%, MCP 30%), certainty low.**
Most daily work can be done through the API, but approvals still need someone
to log in, and the MCP server does less than half of what the API can.

## Score

| | Score | Not documented |
|---|---|---|
| **Headless (API or MCP)** | **70%** | |
| Through the API | 67% | 4 of 27 actions |
| Through the MCP server | 30% | 0 of 27 actions |
| Best case, if every unknown is a yes | 81% | |
| Certainty | Low | |

Certainty is low because the contracts docs need a customer login, and the
unknowns could move the score by 11 points.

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
- The MCP server does much less than the API (30% vs 67%): it has no update,
  approve or send tools.
- Webhooks cover invoices and purchase orders only, not suppliers or requests.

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

Could you tell us:
1. Are these possible today in a way we missed? A link is enough.
2. If not, are they on your roadmap, and when?
3. Does your own product use the same API you give customers?
4. Do you have webhooks for suppliers and purchase requests?

Thanks, Alex
```

## Sources

- API reference: https://docs.example.com/api
- API sign-in: https://docs.example.com/api/auth
- Approvals: https://docs.example.com/api/approvals
- Webhooks: https://docs.example.com/api/webhooks
- MCP server and tool list: https://docs.example.com/mcp
- Contracts (needs login): https://docs.example.com/contracts

## Full tables

The script's full output is in [`score.md`](score.md).
