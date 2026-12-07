#!/usr/bin/env python3
"""Sanity checks for the CSV files in ../data (stdlib only). Exit 1 on any problem."""
import csv
import datetime as dt
import pathlib
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
bad = []

hol = list(csv.DictReader(open(DATA / "nse_trading_holidays.csv", encoding="utf-8")))
seen = set()
for r in hol:
    d = dt.date.fromisoformat(r["date"])
    if d.strftime("%A") != r["weekday"]:
        bad.append(f"weekday mismatch {r['date']}")
    if (d.weekday() >= 5) != (r["on_weekend"] == "yes"):
        bad.append(f"on_weekend wrong {r['date']}")
    if r["date"] in seen:
        bad.append(f"duplicate {r['date']}")
    seen.add(r["date"])
    if not r["source_circular"].startswith("NSE/") or not r["circular_url"].startswith("https://"):
        bad.append(f"missing source {r['date']}")

for name in ("muhurat_sessions.csv", "special_weekend_sessions.csv"):
    for r in csv.DictReader(open(DATA / name, encoding="utf-8")):
        d = dt.date.fromisoformat(r["date"])
        if d.strftime("%A") != r["weekday"]:
            bad.append(f"{name}: weekday mismatch {r['date']}")
        if name == "muhurat_sessions.csv" and r["date"] not in seen:
            bad.append(f"muhurat day {r['date']} is not in the holiday list")

print(f"{len(hol)} holidays, {len(bad)} problems")
for b in bad:
    print("  " + b)
sys.exit(1 if bad else 0)
