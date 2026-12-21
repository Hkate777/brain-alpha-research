#!/usr/bin/env python3
"""Greedy decorrelation: pick the largest factor subset with |pairwise corr| <= threshold.

Methodology ported from GF-creator-code/gp-factor-mining (greedy
|corr| <= 0.70 decorrelation pass over a candidate factor pool). Generic
algorithm, no domain data included -- feed it YOUR factor return matrix.

Usage:
    # factor returns CSV: rows = time, cols = factors (numeric)
    python tools/greedy_decorrelation.py --returns factors.csv --threshold 0.70

    # optionally rank candidates by IC (CSV: factor,ic), best first
    python tools/greedy_decorrelation.py --returns factors.csv --ic ic.csv --threshold 0.70

Output: selected factors, rejected factors with the reason (which already-selected
factor they correlate too strongly with). Deterministic given input order.
"""

import argparse
import csv
import math


def read_matrix(path):
    """Return (factor_names, list of row dicts factor->value)."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        names = header[1:]
        rows = [[float(x) for x in row[1:]] for row in reader if row]
    # transpose: per-factor series
    if not rows:
        raise SystemExit("input has no rows")
    series = {names[j]: [r[j] for r in rows] for j in range(len(names))}
    return names, series


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    if dx == 0 or dy == 0:
        return 0.0
    return num / (dx * dy)


def read_ic(path, names):
    """Read factor,ic pairs; return {factor: ic} for known factors."""
    ic = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = (r.get("factor") or r.get("name") or "").strip()
            if k in names:
                ic[k] = float(r["ic"])
    return ic


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--returns", required=True, help="CSV: rows=time, cols=factors")
    ap.add_argument("--ic", help="optional CSV: factor,ic to rank candidates")
    ap.add_argument("--threshold", type=float, default=0.70)
    args = ap.parse_args()

    names, series = read_matrix(args.returns)
    order = list(names)
    if args.ic:
        icmap = read_ic(args.ic, names)
        order.sort(key=lambda f: -abs(icmap.get(f, 0.0)))

    selected, rejected = [], []
    for f in order:
        conflict = None
        for s in selected:
            c = abs(pearson(series[f], series[s]))
            if c > args.threshold:
                conflict = (s, c)
                break
        if conflict:
            rejected.append((f, conflict[0], conflict[1]))
        else:
            selected.append(f)

    print(f"candidates: {len(names)}  threshold: |corr| <= {args.threshold}")
    print(f"selected ({len(selected)}): {selected}")
    if rejected:
        print(f"rejected ({len(rejected)}):")
        for f, s, c in rejected:
            print(f"  {f}  vs  {s}  (|corr| = {c:.3f})")


if __name__ == "__main__":
    main()
