## What the tool is for

- **Kind of tool:** Procure-to-pay suite ([source](https://www.example.com/product))
- **What people use it for:** Employees request purchases; procurement approves, orders and pays suppliers ([source](https://www.example.com/product))
- **Expected on the API only, not on the MCP** (admin and setup work): user: create; user: read; user: update.

## Score

| Part | Score | Weight | Why it matters |
|---|---|---|---|
| **Overall** | **62%** | | |
| Coverage (headless: API or MCP) | 70% | 45% | Decides whether each step can be done without logging in at all. |
| Events (webhooks) | 38% | 15% | The vendor tells your systems the moment something happens, instead of your side asking every few hours. |
| Built for automation | 57% | 20% | Decides whether a robot can run unattended, safely, on real volumes. |
| Developer experience | 67% | 20% | Decides how many days it takes to build and how often it breaks. |

### Coverage in detail

| | Score | Not documented |
|---|---|---|
| Through the API | 67% | 4 of 27 actions |
| Through the MCP server | 33% | 0 of 24 actions |
| Best case, if every unknown is a yes | 81% | |
| Certainty | Low | |

27 actions scored (27 expected on the API, 24 on the MCP). Yes = 1 point, partly = 0.5, no or unknown = 0. An MCP action whose tools are not published counts as unknown, shown in the last column. Certainty: the unknowns could move the headless score by 11 points; some docs need a login, so they could not be read.

### Events (webhooks): 38%

| Check | Finding | Source |
|---|---|---|
| Webhooks for the main business objects (partly = only a few events) | Partly (Only invoices and purchase orders) | [link](https://docs.example.com/api/webhooks) |
| Webhooks can be set up through the API, not only in the admin screen | No (Endpoints are added in the admin screen only) | [link](https://docs.example.com/api/webhooks) |
| Webhook messages are signed, so you can check they really come from the vendor | Yes (HMAC signature header) | [link](https://docs.example.com/api/webhooks#signatures) |
| Failed webhook deliveries are retried | Not documented (Not mentioned) |  |

### Built for automation: 57%

| Check | Finding | Source |
|---|---|---|
| Works without a person logging in: API key, OAuth client credentials or service account | Yes (OAuth client credentials) | [link](https://docs.example.com/api/auth#client-credentials) |
| Access can be limited to what the automation needs (scopes or roles per key) | Partly (Read or read-write for the whole account; no per-object scopes) | [link](https://docs.example.com/api/auth#scopes) |
| Files such as contracts or invoices can be uploaded and downloaded by API | Yes (Upload files to invoices and orders) | [link](https://docs.example.com/api/attachments) |
| Long lists come in documented pages | Yes (Cursor) | [link](https://docs.example.com/api/pagination) |
| Lists can be filtered, including 'changed since' | Partly (Filter by status; no updated-since filter) | [link](https://docs.example.com/api/invoices#list) |
| Rate limits are published and the response says when to retry | Not documented (Not published) |  |
| Custom fields can be set in the same call that creates the record | No (Custom fields need a second call after the record is created) | [link](https://docs.example.com/api/custom-fields) |

### Developer experience: 67%

| Check | Finding | Source |
|---|---|---|
| REST/JSON or GraphQL for the scored actions (partly = SOAP/XML for some of them) | Yes (REST/JSON) | [link](https://docs.example.com/api) |
| Machine-readable spec you can download (OpenAPI or GraphQL schema) | Yes (OpenAPI) | [link](https://docs.example.com/api/openapi.json) |
| Getting-started guide that ends in a first working call | Yes | [link](https://docs.example.com/api/quickstart) |
| An admin can create the API key or OAuth client in the product, no ticket | Partly (Support has to switch on API access first) | [link](https://docs.example.com/api/auth) |
| Test environment you can use (partly = on request or paid) | Partly (On request) | [link](https://docs.example.com/api/sandbox) |
| Request and response examples on the reference pages | Partly (curl examples only) | [link](https://docs.example.com/api/suppliers) |
| Error format and error codes documented | Yes | [link](https://docs.example.com/api/errors) |
| Docs an AI can read: llms.txt, Markdown pages or a docs MCP | No (No llms.txt or markdown pages) | [link](https://docs.example.com/api) |
| API docs are public, no login needed | Partly behind a login (Contracts module docs need a customer login) | [link](https://docs.example.com/contracts) |

## By business object

| Object | Actions | API | MCP | Headless |
|---|---|---|---|---|
| Supplier | 4 | 88% | 50% | 88% |
| Purchase request | 6 | 67% | 33% | 67% |
| Purchase order | 5 | 70% | 20% | 70% |
| Invoice | 4 | 75% | 25% | 75% |
| Contract | 3 | 0% | 33% | 33% |
| Budget | 2 | 50% | 50% | 50% |
| User | 3 | 100% | MCP not expected | 100% |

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
| User | create (API only) | [Yes](https://docs.example.com/api/users#create) | [No](https://docs.example.com/mcp#tools) | Through SCIM |
| User | read (API only) | [Yes](https://docs.example.com/api/users#list) | [No](https://docs.example.com/mcp#tools) |  |
| User | update (API only) | [Yes](https://docs.example.com/api/users#update) | [No](https://docs.example.com/mcp#tools) |  |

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
| Vendor uses its own public API | Not documented (Not mentioned anywhere in the docs) |  |
| MCP server | Official, hosted by the vendor (12 tools) | [link](https://docs.example.com/mcp) |

## Red flags

- Workflow steps that still need someone to log in: purchase request: approve; purchase request: reject; invoice: approve.
- Workflow steps with no documented way to do them headless: purchase order: send to supplier.
- The MCP server does much less than the API (33% vs 67%).
- Custom fields need extra API calls after the record is created.
- Rate limits are not published. Bulk jobs may be cut off without warning.

