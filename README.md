# NSE market holidays (2016–2026), with Muhurat sessions and a calendar feed

Every NSE trading holiday from 2016 to 2026, each row linked to the NSE circular that declared it, as CSV, JSON and a subscribable `.ics` calendar.

**Last updated:** 8 December 2026 · **Compiled by Abhishek Lalwani, [tietiy.in](https://tietiy.in/)** · Human-readable list: [tietiy.in/nse-holidays-2026](https://tietiy.in/nse-holidays-2026/)

## What is here

| File | Rows | What it holds |
|---|---|---|
| [`data/nse_trading_holidays.csv`](data/nse_trading_holidays.csv) | 212 | Every trading holiday NSE notified for 2016–2026: the annual list, the holidays that fall on a Saturday or Sunday, and the holidays added or moved later in the year (elections, the 22-Jan-2024 public holiday, the 2023 Bakri Id change). |
| [`data/nse_trading_holidays.json`](data/nse_trading_holidays.json) | 212 | Same rows as JSON. |
| [`nse_trading_holidays.ics`](nse_trading_holidays.ics) | 223 events | All holidays as all-day events, plus the 11 Muhurat sessions as timed events (IST). |
| [`data/muhurat_sessions.csv`](data/muhurat_sessions.csv) | 11 | Diwali Muhurat trading, 2016–2026: date, pre-open and normal-market times, from NSE's Muhurat circulars. |
| [`data/special_weekend_sessions.csv`](data/special_weekend_sessions.csv) | 6 | Saturday or Sunday live sessions that were not Muhurat: Union Budget days (2020, 2025, 2026) and the 2024 special sessions. |

Segment: the NSE capital market (equity) segment. NSE's equity derivatives (F&O) segment uses the same trading-holiday list.

**2027 is not included.** As of 8 December 2026, NSE has not published its circular for the 2027 trading holidays (it usually does so in mid-December). The 2027 rows are added only after the circular is out.

### Columns: `nse_trading_holidays.csv`

| Column | Meaning |
|---|---|
| `date` | ISO date (YYYY-MM-DD) |
| `weekday` | Day name |
| `year` | Calendar year |
| `description` | Holiday name as written in the NSE circular |
| `on_weekend` | `yes` if the holiday falls on a Saturday or Sunday (the market is closed anyway) |
| `source_circular` | NSE circular reference, for example `NSE/CMTR/71775` |
| `circular_date` | Date of that circular |
| `circular_url` | Link to the circular on NSE's archive |
| `note` | Muhurat evening sessions, holidays added after the annual list, and dates that were moved |

On the Diwali Laxmi Pujan holiday, NSE is closed for the normal session but holds a short Muhurat session; those rows carry a note and the times are in `muhurat_sessions.csv`.

## Quick use

```python
import pandas as pd
url = "https://raw.githubusercontent.com/tietiy/nse-market-holidays/main/data/nse_trading_holidays.csv"
h = pd.read_csv(url, parse_dates=["date"])
weekday_holidays = h[h.on_weekend == "no"]
```

Subscribe in Google Calendar, Apple Calendar or Outlook with the raw `.ics` URL:
`https://raw.githubusercontent.com/tietiy/nse-market-holidays/main/nse_trading_holidays.ics`

## Sources and how the data was checked

- **Source:** NSE circulars, "Trading holidays for the calendar year YYYY" (Capital Market segment), plus every later circular that added or moved a holiday, and NSE's Muhurat and special-session circulars. Each row links its circular.
- **Check 1, actual trading days:** for 2016 to 7-Dec-2026, every weekday holiday in this file is a day with no NSE F&O bhavcopy, and the only holidays that do have a bhavcopy are weekday Muhurat days (when the evening session traded). The one weekday with no archived F&O file that is not a holiday (30-Mar-2021) was a normal trading day; NSE's archive simply lacks that file.
- **Check 2, NSE's live list:** the 2026 rows match NSE's holiday-master list (20 holidays including weekends) as read on 8-Dec-2026.
- `python3 scripts/validate.py` checks weekdays, duplicates and sources; `python3 scripts/make_ics.py` rebuilds the calendar file.

## Licence and attribution

The compilation is released under **[CC BY 4.0](LICENSE)**. Holiday dates are facts that NSE publishes; this repository holds a list of those dates with links to NSE's circulars, not copies of NSE's documents. Credit line:

> Source: NSE; compiled by tietiy.in (Abhishek Lalwani) — https://github.com/tietiy/nse-market-holidays

Not affiliated with or endorsed by NSE. Provided as is, with no warranty; check NSE's own circulars before relying on a date. Descriptive data, not investment advice. Corrections: open an issue, or write to contact@tietiy.in.

## Citation

```bibtex
@misc{lalwani_nse_market_holidays_2026,
  author       = {Lalwani, Abhishek},
  title        = {NSE market holidays (2016--2026), with Muhurat sessions},
  year         = {2026},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/tietiy/nse-market-holidays}},
  note         = {Compiled from NSE circulars by tietiy.in. Licence: CC BY 4.0}
}
```

## Related open datasets

More free Indian market datasets: [tietiy/india-market-open-data](https://github.com/tietiy/india-market-open-data). Free CSV downloads on the site: [tietiy.in/data](https://tietiy.in/data/).
