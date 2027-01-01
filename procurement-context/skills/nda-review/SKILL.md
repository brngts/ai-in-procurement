---
name: nda-review
description: Check an incoming NDA or confidentiality agreement against Brightwater's standard and list what to change. Use when someone shares an NDA from a supplier or partner and asks if it's OK to sign. If the other side will accept ours, send our template instead.
---

# NDA review

Standard: `policies/contract-standards.md`, section NDAs. Our template:
notion: Legal / Mutual NDA template. Sending ours is always faster than
reviewing theirs, so suggest it first.

## Check

| # | Point | Our standard | Verdict if not |
|---|---|---|---|
| 1 | Mutual | Both sides protected | Push back |
| 2 | Term | Confidentiality for 3 years max | Push back |
| 3 | Definition | Marked or clearly confidential information | Ask |
| 4 | Exceptions | Public, already known, independently developed, required by law | Push back if any missing |
| 5 | Non-solicit, non-compete, exclusivity | None | Legal |
| 6 | Residuals clause (they may use what they remember) | None | Legal |
| 7 | Return or deletion | On request, with a backup exception | Ask |
| 8 | Governing law | Germany, or the other side's EU country | Push back |
| 9 | Purpose | Named, narrow ("evaluating a possible supply of X") | Ask |

Anything not in the table: Legal.

## Output

```
## NDA review: <Party>, <date>
**Verdict:** <Sign after changes | Legal needed | Send our template instead>

| # | Point | Theirs (section) | Ours | Verdict |
|---|---|---|---|---|

**Send-back (draft):** <short message with the changes>
```
Never say you approved it.
