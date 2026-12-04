"""Report DHCP scope utilisation from a CSV.

Usage: python3 main.py sample-scopes.csv
The CSV holds: scope, network, total_addresses, leased_addresses.
Utilisation is leased / total as a whole percent. A scope is FULL at
95% or more, HIGH at 85% or more, otherwise OK. Scopes are listed
highest utilisation first. Scopes with zero total addresses are
reported and skipped.
"""
import argparse
import csv
import sys

FULL_PERCENT = 95
HIGH_PERCENT = 85


def load_scopes(path):
    scopes = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                total = int(row["total_addresses"])
                leased = int(row["leased_addresses"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            if total <= 0:
                skipped += 1
                continue
            scopes.append({
                "scope": row["scope"], "network": row["network"],
                "total": total, "leased": leased,
                "percent": round(100 * leased / total),
            })
    return scopes, skipped


def status(percent):
    if percent >= FULL_PERCENT:
        return "FULL"
    if percent >= HIGH_PERCENT:
        return "HIGH"
    return "OK"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="scopes CSV file")
    args = parser.parse_args(argv)
    scopes, skipped = load_scopes(args.path)
    print(f"DHCP scope utilization: {len(scopes)} scopes")
    for scope in sorted(scopes, key=lambda s: (-s["percent"], s["scope"])):
        print(f"{scope['scope']} ({scope['network']}): {scope['leased']} of "
              f"{scope['total']} leased ({scope['percent']}%) - {status(scope['percent'])}")
    full = sum(1 for s in scopes if status(s["percent"]) == "FULL")
    high = sum(1 for s in scopes if status(s["percent"]) == "HIGH")
    print(f"{full} scope(s) FULL, {high} HIGH.")
    if skipped:
        print(f"Skipped {skipped} row(s) with unreadable or zero totals.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
