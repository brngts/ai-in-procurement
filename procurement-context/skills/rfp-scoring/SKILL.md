---
name: rfp-scoring
description: Score RFP bids with agreed weights and show the ranking, with a page where the weights can be moved. Use when someone has scored bids and asks who wins, or wants the RFP comparison for a meeting.
---

# RFP scoring

Playbook: `playbooks/rfp.md`

The AI never calculates the totals. `scripts/score.py` does.

1. Get the scores per bidder and criterion (0 to 10) and the weights.
   Default weights: price 40, quality 30, delivery 20, sustainability 10.
2. Check weights add up to 100 and every bidder has every score. If not, ask.
3. Run: `python3 skills/rfp-scoring/scripts/score.py scores.csv --weights price=40,quality=30,delivery=20,sustainability=10`
4. Explain the result in three lines: winner, margin, and which weight
   change would flip the ranking (the script prints this).
5. For a meeting: build the page from `outputs/examples/rfp-cloud-hosting.html`.

## Input format (scores.csv)
bidder,price,quality,delivery,sustainability
Bidder A,8,7,7,8
