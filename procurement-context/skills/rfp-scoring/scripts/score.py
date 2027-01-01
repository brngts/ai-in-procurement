#!/usr/bin/env python3
"""Weighted RFP scoring. The numbers come from here, never from the model.

Usage: score.py scores.csv [--weights price=40,quality=30,delivery=20,sustainability=10]
"""
import argparse
import csv
import sys

DEFAULT = "price=40,quality=30,delivery=20,sustainability=10"


def parse_weights(text):
    weights = {}
    for part in text.split(","):
        key, value = part.split("=")
        weights[key.strip()] = float(value)
    if abs(sum(weights.values()) - 100) > 1e-9:
        sys.exit(f"Weights add up to {sum(weights.values())}, not 100.")
    return weights


def rank(rows, weights):
    totals = []
    for row in rows:
        total = sum(float(row[k]) * w / 100 for k, w in weights.items())
        totals.append((row["bidder"], round(total, 2)))
    return sorted(totals, key=lambda t: t[1], reverse=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--weights", default=DEFAULT)
    args = ap.parse_args()
    weights = parse_weights(args.weights)
    with open(args.csv, newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        missing = [k for k in weights if not row.get(k)]
        if missing:
            sys.exit(f"{row['bidder']} has no score for: {', '.join(missing)}")

    ranking = rank(rows, weights)
    print("Rank  Bidder            Score")
    for i, (bidder, total) in enumerate(ranking, 1):
        print(f"{i:<5} {bidder:<17} {total:.2f}")

    # Which single shift of 5 points between two criteria flips first place?
    leader = ranking[0][0]
    flips = []
    for a in weights:
        for b in weights:
            if a == b or weights[a] < 5:
                continue
            w = dict(weights)
            w[a] -= 5
            w[b] += 5
            if rank(rows, w)[0][0] != leader:
                flips.append(f"{a} -5 / {b} +5 -> {rank(rows, w)[0][0]} leads")
    print()
    if flips:
        print("Ranking flips with:", "; ".join(flips))
    else:
        print(f"{leader} stays first with any 5-point weight shift.")


if __name__ == "__main__":
    main()
