# What we ask vendors before we sign

Headless: can we do every action in the platform without logging in?

1. **Full CRUD**: create, read, update (delete is a bonus) on every business object through the API?
2. **Same API**: does your own product run on the API you give us?
3. **MCP server**: do you have one, with real write tools, not just help-doc search?
4. **Webhooks**: do you send events when things change, so we don't poll?
5. **Auth**: OAuth or an API key in the header. No shared logins.

## Gaps we've found (fill in per vendor)
| Vendor | Gap | Raised with | Date |
|---|---|---|---|
