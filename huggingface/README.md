---
license: cc-by-4.0
language:
- en
pretty_name: NSE market holidays (2016-2026)
tags:
- finance
- india
- nse
- stock-market
- calendar
- holidays
size_categories:
- n<1K
configs:
- config_name: holidays
  data_files: data/nse_trading_holidays.csv
- config_name: muhurat_sessions
  data_files: data/muhurat_sessions.csv
- config_name: special_weekend_sessions
  data_files: data/special_weekend_sessions.csv
---

# NSE market holidays (2016-2026)

Every NSE trading holiday from 2016 to 2026 (212 rows, weekend holidays included), each linked to the NSE circular that declared it, plus the 11 Diwali Muhurat sessions and 6 special weekend sessions with their times (IST).

- **Source:** NSE circulars (annual trading-holiday lists and later changes). Each row carries its circular reference and URL.
- **Checked against:** trading days in NSE's F&O bhavcopy archive (2016 to Dec 2026) and NSE's live holiday list for 2026.
- **Not included:** 2027, until NSE publishes its circular.
- **Compiled by:** Abhishek Lalwani, [tietiy.in](https://tietiy.in/). Mirror of [github.com/tietiy/nse-market-holidays](https://github.com/tietiy/nse-market-holidays).
- **Licence:** CC BY 4.0. Credit: "Source: NSE; compiled by tietiy.in". Not affiliated with NSE. Not investment advice.
