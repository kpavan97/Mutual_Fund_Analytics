import pandas as pd
import os


raw_path = "data/raw/"

files = {
    "fund_master":    "01_fund_master.csv",
    "nav_history":    "02_nav_history.csv",
    "aum":            "03_aum_by_fund_house.csv",
    "sip_inflows":    "04_monthly_sip_inflows.csv",
    "category":       "05_category_inflows.csv",
    "folio_count":    "06_industry_folio_count.csv",
    "performance":    "07_scheme_performance.csv",
    "transactions":   "08_investor_transactions.csv",
    "holdings":       "09_portfolio_holdings.csv",
    "benchmark":      "10_benchmark_indices.csv"
}

print("\n--- STEP 1: Loading all 10 datasets ---\n")
dataframes = {}
for name, file in files.items():
    df = pd.read_csv(raw_path + file)
    dataframes[name] = df
    print(f"✅ {name:20s} | Shape: {str(df.shape):15s} | Columns: {df.shape[1]}")

print("\n--- STEP 2: Missing values check ---\n")
for name, df in dataframes.items():
    missing = df.isnull().sum().sum()
    print(f"  {name:20s} → {missing} missing values")

print("\n--- STEP 3: First 2 rows of each dataset ---\n")
for name, df in dataframes.items():
    print(f"\n[{name}]")
    print(df.head(2).to_string())

print("\n--- STEP 4: Explore Fund Master ---\n")
fund = dataframes["fund_master"]
print("Fund Houses  :", list(fund['fund_house'].unique()))
print("Categories   :", list(fund['category'].unique()))
print("Sub-categories:", list(fund['sub_category'].unique()))
print("Risk Grades  :", list(fund['risk_category'].unique()))
print("Plans        :", list(fund['plan'].unique()))

print("\n--- STEP 5: Validate AMFI Codes ---\n")
nav        = dataframes["nav_history"]
fund_codes = set(fund['amfi_code'])
nav_codes  = set(nav['amfi_code'])
missing_codes = fund_codes - nav_codes

print(f"Fund master codes : {len(fund_codes)}")
print(f"NAV history codes : {len(nav_codes)}")
if missing_codes:
    print(f" Missing codes  : {missing_codes}")
else:
    print("All AMFI codes match — no missing codes!")

print("\n--- STEP 6: Data Quality Summary ---\n")
for name, df in dataframes.items():
    dupes   = df.duplicated().sum()
    missing = df.isnull().sum().sum()
    print(f"  {name:20s} | Rows: {len(df):>6} | Duplicates: {dupes} | Missing: {missing}")

print("\n" + "=" * 60)
print(" DATA INGESTION COMPLETE")
print("=" * 60)