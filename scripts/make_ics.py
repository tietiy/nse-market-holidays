#!/usr/bin/env python3
"""Build nse_trading_holidays.ics from the CSV files in ../data (stdlib only).

Usage:  python3 scripts/make_ics.py
Writes: nse_trading_holidays.ics (all-day holiday events + timed Muhurat sessions,
        times in Asia/Kolkata).
"""
import csv
import datetime as dt
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STAMP = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line: str) -> str:
    out, cur = [], line.encode("utf-8")
    while len(cur) > 75:
        cut = 75
        while (cur[cut] & 0xC0) == 0x80:  # do not split a UTF-8 character
            cut -= 1
        out.append(cur[:cut].decode())
        cur = b" " + cur[cut:]
    out.append(cur.decode())
    return "\r\n".join(out)


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


lines = [
    "BEGIN:VCALENDAR", "VERSION:2.0",
    "PRODID:-//tietiy.in//NSE market holidays open data//EN",
    "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
    "X-WR-CALNAME:NSE trading holidays (tietiy open data)",
    "X-WR-TIMEZONE:Asia/Kolkata",
    "X-WR-CALDESC:NSE equity and F&O trading holidays and Muhurat sessions from NSE circulars. Compiled by Abhishek Lalwani\\, tietiy.in. Not affiliated with NSE.",
    "BEGIN:VTIMEZONE", "TZID:Asia/Kolkata", "BEGIN:STANDARD", "DTSTART:19700101T000000",
    "TZOFFSETFROM:+0530", "TZOFFSETTO:+0530", "TZNAME:IST", "END:STANDARD", "END:VTIMEZONE",
]

for r in csv.DictReader(open(DATA / "nse_trading_holidays.csv", encoding="utf-8")):
    d = dt.date.fromisoformat(r["date"])
    desc = f"NSE trading holiday (equity and F&O). Source: {r['source_circular']} dated {r['circular_date']} {r['circular_url']}"
    if r["note"]:
        desc += f". {r['note']}"
    lines += [
        "BEGIN:VEVENT",
        f"UID:nse-holiday-{r['date']}-{slug(r['description'])}.open-data.tietiy.in",
        f"DTSTAMP:{STAMP}",
        f"DTSTART;VALUE=DATE:{d:%Y%m%d}",
        f"DTEND;VALUE=DATE:{d + dt.timedelta(days=1):%Y%m%d}",
        f"SUMMARY:{esc('NSE holiday: ' + r['description'])}",
        f"DESCRIPTION:{esc(desc)}",
        "TRANSP:TRANSPARENT",
        "END:VEVENT",
    ]

for r in csv.DictReader(open(DATA / "muhurat_sessions.csv", encoding="utf-8")):
    d = r["date"].replace("-", "")
    s = r["normal_market_start"].replace(":", "") + "00"
    e = r["normal_market_end"].replace(":", "") + "00"
    desc = (f"NSE Muhurat trading. Pre-open {r['pre_open_start']}-{r['pre_open_end']}, normal market "
            f"{r['normal_market_start']}-{r['normal_market_end']} IST. Source: {r['source_circular']} {r['circular_url']}")
    if r["note"]:
        desc += f". {r['note']}"
    lines += [
        "BEGIN:VEVENT",
        f"UID:nse-muhurat-{r['date']}.open-data.tietiy.in",
        f"DTSTAMP:{STAMP}",
        f"DTSTART;TZID=Asia/Kolkata:{d}T{s}",
        f"DTEND;TZID=Asia/Kolkata:{d}T{e}",
        "SUMMARY:NSE Muhurat trading session",
        f"DESCRIPTION:{esc(desc)}",
        "END:VEVENT",
    ]

lines.append("END:VCALENDAR")
(ROOT / "nse_trading_holidays.ics").write_text("\r\n".join(fold(x) for x in lines) + "\r\n", encoding="utf-8")
print("wrote nse_trading_holidays.ics")
