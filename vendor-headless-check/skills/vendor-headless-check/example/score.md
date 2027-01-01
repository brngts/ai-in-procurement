## Headless score

| | Score | Not documented |
|---|---|---|
| **Headless (API or MCP)** | **70%** | |
| Through the API | 67% | 4 of 27 actions |
| Through the MCP server | 30% | 0 of 27 actions |
| Best case, if every unknown is a yes | 81% | |
| Certainty | Low | |

27 actions scored. Yes = 1 point, partly = 0.5, no or unknown = 0. Certainty: the unknowns could move the headless score by 11 points; some docs need a login, so they could not be read.

## By business object

| Object | Actions | API | MCP | Headless |
|---|---|---|---|---|
| Supplier | 4 | 88% | 50% | 88% |
| Purchase request | 6 | 67% | 33% | 67% |
| Purchase order | 5 | 70% | 20% | 70% |
| Invoice | 4 | 75% | 25% | 75% |
| Contract | 3 | 0% | 33% | 33% |
| Budget | 2 | 50% | 50% | 50% |
| User | 3 | 100% | 0% | 100% |

## Every action

| Object | Action | API | MCP | Note |
|---|---|---|---|---|
| Supplier | create | [Yes](https://docs.example.com/api/suppliers#create) | [Yes](https://docs.example.com/mcp#tools) |  |
| Supplier | read | [Yes](https://docs.example.com/api/suppliers#list) | [Yes](https://docs.example.com/mcp#tools) |  |
| Supplier | update | [Yes](https://docs.example.com/api/suppliers#update) | [No](https://docs.example.com/mcp#tools) | MCP tool list has no update_supplier |
| Supplier | delete (not scored) | [No](https://docs.example.com/api/suppliers) | [No](https://docs.example.com/mcp#tools) | Archive only in the UI |
| Supplier | upload document | [Partly](https://docs.example.com/api/attachments) | [No](https://docs.example.com/mcp#tools) | PDF only |
| Purchase request | create | [Yes](https://docs.example.com/api/requests#create) | [Yes](https://docs.example.com/mcp#tools) |  |
| Purchase request | read | [Yes](https://docs.example.com/api/requests#list) | [Yes](https://docs.example.com/mcp#tools) |  |
| Purchase request | update | [Yes](https://docs.example.com/api/requests#update) | [No](https://docs.example.com/mcp#tools) |  |
| Purchase request | submit | [Yes](https://docs.example.com/api/requests#submit) | [No](https://docs.example.com/mcp#tools) |  |
| Purchase request | approve | [No](https://docs.example.com/api/approvals) | [No](https://docs.example.com/mcp#tools) | Approvals only in the UI or the mobile app |
| Purchase request | reject | [No](https://docs.example.com/api/approvals) | [No](https://docs.example.com/mcp#tools) |  |
| Purchase order | create | [Yes](https://docs.example.com/api/orders#create) | [No](https://docs.example.com/mcp#tools) |  |
| Purchase order | read | [Yes](https://docs.example.com/api/orders#list) | [Yes](https://docs.example.com/mcp#tools) |  |
| Purchase order | update | [Partly](https://docs.example.com/api/orders#update) | [No](https://docs.example.com/mcp#tools) | Only header fields, not lines |
| Purchase order | send to supplier | ? | [No](https://docs.example.com/mcp#tools) | Not in the API reference |
| Purchase order | cancel | [Yes](https://docs.example.com/api/orders#cancel) | [No](https://docs.example.com/mcp#tools) |  |
| Invoice | create | [Yes](https://docs.example.com/api/invoices#create) | [No](https://docs.example.com/mcp#tools) |  |
| Invoice | read | [Yes](https://docs.example.com/api/invoices#list) | [Yes](https://docs.example.com/mcp#tools) |  |
| Invoice | update | [Yes](https://docs.example.com/api/invoices#update) | [No](https://docs.example.com/mcp#tools) |  |
| Invoice | approve | [No](https://docs.example.com/api/approvals) | [No](https://docs.example.com/mcp#tools) |  |
| Contract | create | ? | [No](https://docs.example.com/mcp#tools) | Contracts page needs a customer login |
| Contract | read | ? | [Yes](https://docs.example.com/mcp#tools) |  |
| Contract | update | ? | [No](https://docs.example.com/mcp#tools) |  |
| Budget | read | [Yes](https://docs.example.com/api/budgets) | [Yes](https://docs.example.com/mcp#tools) |  |
| Budget | update | [No](https://docs.example.com/api/budgets) | [No](https://docs.example.com/mcp#tools) | Read-only in the API |
| User | create | [Yes](https://docs.example.com/api/users#create) | [No](https://docs.example.com/mcp#tools) | Through SCIM |
| User | read | [Yes](https://docs.example.com/api/users#list) | [No](https://docs.example.com/mcp#tools) |  |
| User | update | [Yes](https://docs.example.com/api/users#update) | [No](https://docs.example.com/mcp#tools) |  |

## Needs a login today (or not documented)

- Purchase request: approve (not possible, the API docs say no)
- Purchase request: reject (not possible, the API docs say no)
- Purchase order: send to supplier (not documented)
- Invoice: approve (not possible, the API docs say no)
- Contract: create (not documented)
- Contract: update (not documented)
- Budget: update (not possible, the API docs say no)

## Platform signals

| Signal | Finding | Source |
|---|---|---|
| API sign-in | OAuth and API key | [link](https://docs.example.com/api/auth) |
| Webhooks | Partly (Only invoices and purchase orders) | [link](https://docs.example.com/api/webhooks) |
| Vendor uses its own public API | Not documented (Not mentioned anywhere in the docs) |  |
| MCP server | Official, hosted by the vendor (12 tools) | [link](https://docs.example.com/mcp) |
| Docs access | Partly behind a login (Contracts module docs need a customer login) | [link](https://docs.example.com/contracts) |

## Red flags

- Workflow steps that still need someone to log in: purchase request: approve; purchase request: reject; invoice: approve.
- Workflow steps with no documented way to do them headless: purchase order: send to supplier.
- The MCP server does much less than the API (30% vs 67%).

