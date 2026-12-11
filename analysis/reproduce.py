"""Reproduce the reach tables of teho Research 004 from data/google-maps-top-3-uk.csv.

usage: python3 analysis/reproduce.py            print both tables
       python3 analysis/reproduce.py --check    also compare with analysis/expected_output.txt

Python 3.8 or later, standard library only.

Estimates
- Reach at 1.5 km (3 km): mean over businesses of the share of the 8 (16) grid points 1.5 km (3 km)
  from the town centre where the business is in the top 3. Businesses without a value for a ring are
  left out of that ring's mean.
- 95 % interval: percentile bootstrap that resamples whole towns (2,000 draws, seed 20261122),
  because businesses of one town compete for the same three places and are not independent.
  This is the procedure of the original analysis, so the intervals match the published ones.
"""
import csv
import math
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "google-maps-top-3-uk.csv"
EXPECTED = HERE / "expected_output.txt"
SEED = 20261122
DRAWS = 2000
TRADES = ["restaurant", "beauty_salon", "dentist", "plumber"]
GROUPS = ["fewest", "middle", "most"]


def load():
    with open(DATA, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["town"] = int(r["town"])
        r["reviews"] = int(r["reviews"])
        r["points_top3_of_25"] = int(r["points_top3_of_25"])
        for k in ("share_top3_1_5km", "share_top3_3km"):
            r[k] = None if r[k] == "" else float(r[k])
    return rows


def mean_of(rows, field):
    values = [r[field] for r in rows if r[field] is not None]
    return statistics.fmean(values) if values else None


def town_bootstrap(rows, field):
    """2.5 and 97.5 percentiles of the mean over resamples of whole towns."""
    towns = {}
    for r in rows:
        towns.setdefault(r["town"], []).append(r)
    keys = sorted(towns)
    rng = random.Random(SEED)
    values = []
    for _ in range(DRAWS):
        sample = [r for k in rng.choices(keys, k=len(keys)) for r in towns[k]]
        v = mean_of(sample, field)
        if v is not None:
            values.append(v)
    values.sort()
    last = len(values) - 1
    return values[math.floor(0.025 * last)], values[math.ceil(0.975 * last)]


def pct(v):
    return f"{100 * v:.0f} %"


def estimate(rows, field):
    lo, hi = town_bootstrap(rows, field)
    return f"{pct(mean_of(rows, field))} [{100 * lo:.0f} to {100 * hi:.0f}]"


def report():
    rows = load()
    out = [f"Data: {DATA.name}, {len(rows)} businesses in {len({r['town'] for r in rows})} towns", ""]
    out.append("Table 1. Reach of the businesses in the top 3 at the town centre")
    out.append(f"{'trade':14s}{'businesses':>12s}{'towns':>7s}  {'top 3 at 1.5 km':18s}{'top 3 at 3 km':16s}{'median points of 25':>20s}")
    for t in TRADES:
        rs = [r for r in rows if r["trade"] == t]
        out.append(f"{t:14s}{len(rs):12d}{len({r['town'] for r in rs}):7d}  {estimate(rs, 'share_top3_1_5km'):18s}"
                   f"{estimate(rs, 'share_top3_3km'):16s}{statistics.median(r['points_top3_of_25'] for r in rs):>20g}")
    out += ["", "Table 2. Top 3 at 3 km by number of reviews (thirds within each trade)"]
    out.append(f"{'trade':14s}" + "".join(f"{g:>16s}" for g in GROUPS))
    for t in TRADES:
        cells = [estimate([r for r in rows if r["trade"] == t and r["review_group"] == g], "share_top3_3km") for g in GROUPS]
        out.append(f"{t:14s}" + "".join(f"{c:>16s}" for c in cells))
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    text = report()
    sys.stdout.write(text)
    if "--check" in sys.argv:
        same = EXPECTED.read_text(encoding="utf-8") == text
        print("CHECK", "OK: output equals expected_output.txt" if same else "FAILED: output differs from expected_output.txt")
        sys.exit(0 if same else 1)
