"""Explicit retrieval only; normal notebook runs read the verified local snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import pandas as pd
import yfinance as yf

parser = argparse.ArgumentParser()
parser.add_argument("--output", default="data_download", help="Empty destination, relative to project root")
args = parser.parse_args()
PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / args.output
DATA_DIR.mkdir(parents=True, exist_ok=True)
filenames = ["spy_daily.csv", "vix_daily.csv", "spy_vix_daily.csv"]
if any((DATA_DIR / name).exists() for name in filenames):
    raise SystemExit("Refusing to overwrite an existing CSV snapshot. Choose an empty destination.")

spy = yf.download(
    "SPY",
    start="2010-01-01",
    end="2026-01-01",  # End date is exclusive: includes all of 2025
    interval="1d",
    auto_adjust=False,
    actions=True,
    progress=False,
    multi_level_index=False,
)

if spy.empty:
    raise RuntimeError("No SPY data downloaded. Check the download error.")

spy.index.name = "Date"
spy.to_csv(DATA_DIR / "spy_daily.csv")

print("Rows:", len(spy))
print("First date:", spy.index.min())
print("Last date:", spy.index.max())
print("Columns:", spy.columns.tolist())
print("\nMissing values:")
print(spy.isna().sum())


VIX_URL = (
    "https://cdn-api.cboe.com/api/global/us_indices/"
    "daily_prices/VIX_History.csv"
)

import ssl
import certifi
from urllib.request import urlopen

ssl_context = ssl.create_default_context(cafile=certifi.where())

with urlopen(VIX_URL, context=ssl_context, timeout=30) as response:
    vix = pd.read_csv(response)
vix.columns = vix.columns.str.strip()

vix["DATE"] = pd.to_datetime(vix["DATE"], format="%m/%d/%Y")
vix = vix.set_index("DATE").sort_index()
vix.index.name = "Date"

# Keep the same study period as SPY.
vix = vix.loc["2010-01-01":"2025-12-31"].copy()

if vix.empty:
    raise RuntimeError("No VIX observations found for the study period.")

vix.to_csv(DATA_DIR / "vix_daily.csv")

print("Rows:", len(vix))
print("First date:", vix.index.min())
print("Last date:", vix.index.max())
print("Duplicate dates:", vix.index.duplicated().sum())
print("\nMissing values:")
print(vix.isna().sum())


market = spy.join(
    vix[["CLOSE"]].rename(columns={"CLOSE": "VIX_Close"}),
    how="left",
    validate="one_to_one",
).sort_index()

assert len(market) == len(spy), "Unexpected change in row count."
assert market["VIX_Close"].notna().all(), "Missing VIX observations."

market.to_csv(DATA_DIR / "spy_vix_daily.csv")

print("Combined rows:", len(market))
print("Date range:", market.index.min(), "to", market.index.max())
print("Missing VIX values:", market["VIX_Close"].isna().sum())


expected = json.loads((PROJECT_DIR / "data" / "sha256.json").read_text())
matching = True
for name, recorded in expected.items():
    current = hashlib.sha256((DATA_DIR / name).read_bytes()).hexdigest()
    print(f"{name}: {current}; matches original: {current == recorded}")
    matching = matching and current == recorded
if not matching:
    raise SystemExit("Retrieved snapshot differs from the original. Preserve original files; do not silently update hashes or reported results.")
print("All retrieved files match the recorded snapshot.")
