## AI review: Wrenfield AI (Business plan), 2027-01-07
**Kind:** AI tool (bought for its AI) · **Tier:** Tier 3 (records calls with personal data) · **Route:** questions to vendor, DPO in parallel

| # | Question | Answer | Source | Status |
|---|---|---|---|---|
| 1 | Training | Not used for training on Business plan, opt-out default on | DPA 4.2 | Meets |
| 2 | Model providers | Two named LLM providers, US and EU regions | Sub-processor page, read 2027-01-07 | Fallback |
| 3 | Retention | Transcripts kept until deleted. Provider retention not stated | Terms 8.1 | Unknown |
| 4 | Human access | Support can view with customer permission | Trust page | Meets |
| 5 | Model changes | Not addressed | | Unknown |
| 6 | Outputs | Customer owns outputs | Terms 6.3 | Meets |
| 7 | Admin control | Per-workspace on/off, audit log on Enterprise only | Plan page | Fallback |
| 8 | Automated decisions | "Deal score" feature rates sales calls | Product docs | DPO first |

### Switch on before go-live
- [ ] EU region for all workspaces
- [ ] SSO and enforced MFA
- [ ] Recording consent message on every call
- [ ] "Deal score" off until the DPO decides

### Questions for Wrenfield AI (draft, Procurement sends)
1. How long do your model providers keep transcripts and prompts? Is zero retention available?
2. Do you notify customers before changing model providers?
3. Is the audit log available on the Business plan, or only on Enterprise, and at what price?

### Not checked
- Security report (SOC 2 requested, not received).
