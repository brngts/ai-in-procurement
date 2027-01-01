# What to ask a vendor before you sign

You will buy 80% of your tools. The 20% that makes your team different, you
build yourself. No vendor will build it for you, so before you sign, check
whether they let you.

## The big one: headless

> Can we do every action in your platform without logging into it?

Headless means a buyer asks in Slack, an agent does the job through the
vendor's API, and nobody opens the login page. Four things make it possible.

### 1. Full CRUD

> Can we create, read, update and delete every business object through your API?

Every object, not just the main one: suppliers, purchase orders, invoices,
contracts, approvals, cost centers. Delete is a bonus. Sign-in should be OAuth
or an API key in the header, never a shared login.

Red flag: read-only, or "contact support".

### 2. The same API

> Does your own product run on the API you give us?

Some vendors have an internal API for new features and a public one that gets
them months later, if at all. If they use the same API as you, you can build
on a new feature the day it ships.

### 3. An MCP server

> Do you have an official MCP server with the same actions as the UI?

Good: official, maintained, runs with each user's own permissions, and has
real actions such as `create_purchase_order`, `update_supplier`,
`approve_invoice`, not only `list_` and `get_`.

Red flag: the only tool is something like `search_help_docs`. Your AI can read
their manual but can't do anything in their system.

### 4. Webhooks

> Do you send an event the moment something changes?

With a webhook, their tool tells yours when a contract is signed and your
workflow runs in seconds. Without it, your side has to check every few hours
and is always late. Ask for events on every business object, with retries.

## Let a skill check it for you

The `vendor-headless-check` skill in this kit reads a vendor's public docs and
scores how much you can do without logging in: API and MCP separately, with a
link for every finding, what it couldn't check, and a message to your customer
success manager about the gaps. See [`../vendor-headless-check/`](../vendor-headless-check/).

## Keep a list

Note every gap you find per vendor (what's missing, who you raised it with,
when), so it goes into the next renewal conversation. The example context repo
has a template: `procurement-context/knowledge/vendor-questions.md`.
