import requests
import pandas as pd
import os

print("=" * 60)
print("BLUESTOCK FINTECH — LIVE NAV FETCH")
print("=" * 60)

funds = {
    "SBI_Bluechip":    "119551",
    "ICICI_Bluechip":  "120503",
    "Nippon_LargeCap": "118632",
    "Axis_Bluechip":   "119092",
    "Kotak_Bluechip":  "120841"
}

print("\n--- Fetching live NAV from mfapi.in ---\n")

all_frames = []
for name, code in funds.items():
    try:
        url      = f"https://api.mfapi.in/mf/{code}"
        response = requests.get(url, timeout=10)
        data     = response.json()
        df       = pd.DataFrame(data['data'])
        df['scheme_name'] = data['meta']['scheme_name']
        df['amfi_code']   = code
        df['fund_house']  = data['meta']['fund_house']
        filepath = f"data/raw/{name}_live_nav.csv"
        df.to_csv(filepath, index=False)
        all_frames.append(df)
        print(f" {name:20s} → {len(df):>5} rows | {data['meta']['scheme_name'][:40]}")
    except Exception as e:
        print(f" {name} failed: {e}")

print("\n--- Saving combined file ---")
combined = pd.concat(all_frames, ignore_index=True)
combined.to_csv("data/processed/live_nav_combined.csv", index=False)

print(f"\n Combined file saved → data/processed/live_nav_combined.csv")
print(f" Total rows: {len(combined):,}")
print(f" Funds fetched: {len(all_frames)}")
print("\n" + "=" * 60)
print(" LIVE NAV FETCH COMPLETE")
print("=" * 60)