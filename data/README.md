# Data provenance and snapshot verification

## Sources and collection

- SPY: Yahoo Finance through `yfinance==1.8.0`, ticker SPY, daily interval,
  start `2010-01-01`, exclusive end `2026-01-01`, `auto_adjust=False`, `actions=True`.
  Source documentation: https://ranaroussi.github.io/yfinance/
- VIX: Cboe's daily historical CSV:
  https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv
  Source page: https://www.cboe.com/tradable-products/vix/vix-historical-data
  HTTPS certificate verification remains enabled using the pinned certifi bundle.
- The snapshot fingerprints were supplied by the author on 2026-12-02.
  The original cells did not record an exact download timestamp; none is invented.

## Observations and transformations

One row is a date. The selected period is 2010-01-04 through 2025-12-31.
`spy_daily.csv` contains 4,024 rows; `vix_daily.csv` contains 4,051 rows;
`spy_vix_daily.csv` contains the 4,024-row SPY-date left join with VIX close renamed
`VIX_Close`. There are no duplicate dates or missing joined VIX closes in the recorded
audit. Twenty-seven VIX-only dates are omitted. No forward filling is used.

Future five-session sample volatility is noisy; VIX has a different horizon and
option-implied interpretation. The strategy's next-open holding period differs from
the forecast target. Adjusted opens are an approximation to distribution-adjusted returns.

## Rights and publication

Free access is not permission to redistribute. Redistribution rights have not been
established. Do not commit raw CSVs or create a public data release containing them.
Use the provider downloads subject to their terms. Keep the original local snapshot.

## Recorded SHA-256

| File | SHA-256 |
| --- | --- |
| `spy_daily.csv` | `2bdbf01314de5709cdfa0b82ea72836b237603abf0346faa79d90b1f5a9a1ea2` |
| `vix_daily.csv` | `cf79a63210ec916a68c379721f3bf8f7a270ae2a95498d0361e9a7722d663d41` |
| `spy_vix_daily.csv` | `e79138d32861f7cf7cbcdf4c9e456f28490827f6a435430d0416dbfdf5aca0f1` |

The notebook verifies every hash in `sha256.json` before reading the files and fitting
models. It does not rewrite this manifest or download during a normal run.

## Retrieval on another machine

From the project root, using the pinned environment:

```text
python -m pip install -r requirements.txt
python download_data.py --output data_download
```

No key or account is supplied by this script. Provider access may be limited or change.
The script refuses to overwrite existing CSV files and reports whether downloads
match the original hashes. If all match, copy the three CSVs into `data/`. On a new
machine with no CSVs present, `python download_data.py --output data` is also allowed.

If hashes differ, do not bypass the check or replace the original snapshot silently.
Historical prices or adjustments may have changed; this also depends on serialization
and package versions. Exact replication of the submitted results then requires the
original snapshot through a permitted route, or a documented new snapshot and rerun.
No public archival availability of the original Yahoo snapshot is claimed.
