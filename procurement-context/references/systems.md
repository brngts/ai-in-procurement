# Systems and how the AI reaches them

| What | System (example) | How the AI reaches it | Access |
|---|---|---|---|
| Suppliers, POs, invoices | ERP | MCP server | Read, create drafts |
| Purchase requests, approvals | P2P tool | MCP server + webhooks | Read, create |
| Contracts | Contract repository | MCP server | Read |
| Policies | Notion | Notion MCP | Read |
| Requests, questions | Slack #purchase-requests | n8n agent | Read, reply |
| Sub-workflows (checks, tiers, approvers) | n8n | Tool calls, published over MCP | Run |

Rule: if a system has no API or MCP for an action, note it in
`knowledge/vendor-questions.md`. It goes into the next renewal conversation.
