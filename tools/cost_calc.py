#!/usr/bin/env python3
"""Tiny cost calculator for Apify Actor runs. Standard library only.

Compute units (CU) = memory in GB x run time in hours. The price of one CU
depends on your plan; the measured runs in this repo were billed at 0.20 USD
per CU, so that is the default. Change it with --usd-per-cu.

Examples:
  python3 tools/cost_calc.py --memory-mb 4096 --seconds 107.833 \
      --event video-minute-hd=0.03:1
  python3 tools/cost_calc.py --check-csv data/run_costs.csv
"""
import argparse
import csv
import sys

DEFAULT_USD_PER_CU = 0.20


def compute_units(memory_mb, seconds):
    """CU for one run: GB x hours."""
    if memory_mb <= 0 or seconds < 0:
        raise ValueError("memory_mb must be > 0 and seconds >= 0")
    return (memory_mb / 1024.0) * (seconds / 3600.0)


def compute_usd(cu, usd_per_cu=DEFAULT_USD_PER_CU):
    return cu * usd_per_cu


def list_charge(events, prices):
    """Sum of count x list price. events and prices map event name to a number."""
    total = 0.0
    for name, count in events.items():
        if name not in prices:
            raise KeyError(f"no price for event {name!r}")
        total += count * prices[name]
    return total


def usage_share(usage_usd, charge_usd):
    """Platform usage as a fraction of the list charge, or None if the charge is 0."""
    if charge_usd <= 0:
        return None
    return usage_usd / charge_usd


def cap_allows_event(max_total_charge_usd, event_price_usd):
    """True if a per-run cost cap leaves room for at least one such event."""
    return max_total_charge_usd >= event_price_usd


def parse_pairs(text):
    """'a:1;b:2' -> {'a': 1.0, 'b': 2.0}. Empty string -> {}."""
    out = {}
    for part in filter(None, (text or "").split(";")):
        name, _, value = part.rpartition(":")
        out[name] = float(value)
    return out


def check_csv(path, tolerance=1e-8):
    """Check that event_list_charge_usd equals sum(count x price) in every row.
    Returns a list of problems (empty means all rows agree)."""
    problems = []
    with open(path, newline="") as handle:
        for row in csv.DictReader(handle):
            events = parse_pairs(row["events_recorded"])
            prices = parse_pairs(row["event_list_prices_usd"])
            expected = list_charge(events, prices)
            logged = float(row["event_list_charge_usd"] or 0)
            if abs(expected - logged) > tolerance:
                problems.append(f"{row['id']}: charge {logged} != {expected}")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--memory-mb", type=float)
    ap.add_argument("--seconds", type=float)
    ap.add_argument("--usd-per-cu", type=float, default=DEFAULT_USD_PER_CU)
    ap.add_argument("--event", action="append", default=[], metavar="NAME=PRICE:COUNT")
    ap.add_argument("--check-csv", metavar="PATH")
    args = ap.parse_args(argv)

    if args.check_csv:
        problems = check_csv(args.check_csv)
        for p in problems:
            print(p)
        print("ok" if not problems else f"{len(problems)} problem(s)")
        return 1 if problems else 0

    if args.memory_mb is None or args.seconds is None:
        ap.error("give --memory-mb and --seconds, or --check-csv")
    cu = compute_units(args.memory_mb, args.seconds)
    usd = compute_usd(cu, args.usd_per_cu)
    print(f"compute units: {cu:.6f}")
    print(f"compute cost:  {usd:.6f} USD at {args.usd_per_cu} USD per CU")
    events, prices = {}, {}
    for item in args.event:
        name, _, rest = item.partition("=")
        price, _, count = rest.partition(":")
        prices[name] = float(price)
        events[name] = float(count or 1)
    if events:
        charge = list_charge(events, prices)
        print(f"list charge:   {charge:.6f} USD")
        share = usage_share(usd, charge)
        print(f"compute as a share of list charge: {share * 100:.1f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
