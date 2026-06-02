import pandas as pd
import shutil
import os

print("=" * 60)
print("BLUESTOCK FINTECH — DATA CLEANING")
print("=" * 60)

os.makedirs("data/processed", exist_ok=True)

# --- 1. Clean NAV History ---
print("\n[1] Cleaning NAV History...")
nav = pd.read_csv("data/raw/02_nav_history.csv")
before = len(nav)
nav['date'] = pd.to_datetime(nav['date'])
nav = nav.sort_values(['amfi_code', 'date'])
nav = nav.drop_duplicates()
nav = nav[nav['nav'] > 0]
nav.to_csv("data/processed/clean_nav_history.csv", index=False)
print(f"    Before: {before} rows → After: {len(nav)} rows")
print(f"     Saved: clean_nav_history.csv")

# --- 2. Clean Transactions ---
print("\n[2] Cleaning Transactions...")
tx = pd.read_csv("data/raw/08_investor_transactions.csv")
before = len(tx)
tx['transaction_date'] = pd.to_datetime(tx['transaction_date'])
tx = tx[tx['amount_inr'] > 0]
tx = tx.drop_duplicates()
tx['transaction_type'] = tx['transaction_type'].str.strip().str.title()
tx['kyc_status']       = tx['kyc_status'].str.strip()
tx.to_csv("data/processed/clean_transactions.csv", index=False)
print(f"    Before: {before} rows → After: {len(tx)} rows")
print(f"     Saved: clean_transactions.csv")

# --- 3. Clean Performance ---
print("\n[3] Cleaning Performance...")
perf = pd.read_csv("data/raw/07_scheme_performance.csv")
before = len(perf)
perf = perf.dropna(subset=['sharpe_ratio'])
perf = perf[perf['expense_ratio_pct'].between(0.1, 2.5)]
perf.to_csv("data/processed/clean_performance.csv", index=False)
print(f"    Before: {before} rows → After: {len(perf)} rows")
print(f"     Saved: clean_performance.csv")

# --- 4. Clean SIP Inflows ---
print("\n[4] Cleaning SIP Inflows...")
sip = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")
sip['yoy_growth_pct'] = sip['yoy_growth_pct'].fillna(0)
sip.to_csv("data/processed/clean_sip_inflows.csv", index=False)
print(f"    Rows: {len(sip)} | Missing yoy_growth filled with 0")
print(f"    Saved: clean_sip_inflows.csv")

# --- 5. Copy remaining clean files ---
print("\n[5] Copying remaining files...")
copy_files = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]
for f in copy_files:
    shutil.copy(f"data/raw/{f}", f"data/processed/clean_{f}")
    print(f"   Copied: {f}")

print("\n" + "=" * 60)
print(" DATA CLEANING COMPLETE")
print(f"All clean files saved to data/processed/")
print("=" * 60)