# Changelog — NSE market holidays

Semantic versioning: PATCH = new or corrected rows (same columns); MINOR = columns or files added; MAJOR = a change that can break a reader. Each MINOR / MAJOR version is a GitHub Release with a DOI on Zenodo.

## 2.0.1 — 2026-12-23

Data till 2027-12-25. nse_trading_holidays.csv: +19 rows.

## 2.0.0 — 2026-12-19

nse_trading_holidays.json is now an object {source, licence, cite, dataset, version, records} instead of a bare list (read `records`). Every CSV gains row_id and source at the end. datapackage.json, SHA256SUMS and CHANGELOG.md added.

## 1.0.0 — 2026-12-08

First release: NSE trading holidays 2016 to 2026 with circulars, Muhurat sessions, special weekend sessions, ICS calendar.
