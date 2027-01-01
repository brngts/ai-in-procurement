# Contract standards

Source of truth: notion: Legal / Supplier contract standards
Owner: Legal · Changes need Legal review (see CODEOWNERS)

What we accept in a supplier contract. The contract-review skill compares
clause by clause against this table.

| Clause | Our standard | Acceptable | Flag to Legal |
|---|---|---|---|
| Payment terms | 30 days net | 45 to 60 days | Prepayment above 10k EUR |
| Term | 12 months | Up to 36 months with a price cap | Longer than 36 months |
| Auto-renewal | None | Yes, if notice is 60 days or less | Notice longer than 90 days |
| Price increase | Fixed for the term | Capped at 5% or CPI a year | Uncapped |
| Liability cap | 12 months of fees | 6 months of fees | Unlimited for us, or none for them |
| Data protection | DPA signed, EU hosting | EU SCCs for non-EU hosting | No DPA when personal data is processed |
| Termination | For convenience, 30 days | For convenience, 90 days | Only for cause |
| Governing law | Germany | Other EU, Delaware | Anything else |
| Audit right | Yes | On request, once a year | None (Tier 3 only) |

## NDAs
Handled by `skills/nda-review/`. Term three years at most, mutual only, no
non-solicit or non-compete, governing law Germany or Delaware.
