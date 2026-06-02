from sqlalchemy import create_engine
import pandas as pd
import os

print("=" * 60)
print("BLUESTOCK FINTECH — LOAD TO DATABASE")
print("=" * 60)

os.makedirs("data/db", exist_ok=True)
engine = create_engine('sqlite:///data/db/bluestock_mf.db')

tables = {
    "dim_fund":          "data/processed/clean_01_fund_master.csv",
    "fact_nav":          "data/processed/clean_nav_history.csv",
    "fact_transactions": "data/processed/clean_transactions.csv",
    "fact_performance":  "data/processed/clean_performance.csv",
    "fact_aum":          "data/processed/clean_03_aum_by_fund_house.csv",
    "fact_sip":          "data/processed/clean_sip_inflows.csv",
    "fact_categories":   "data/processed/clean_05_category_inflows.csv",
    "fact_folios":       "data/processed/clean_06_industry_folio_count.csv",
    "fact_holdings":     "data/processed/clean_09_portfolio_holdings.csv",
    "fact_benchmark":    "data/processed/clean_10_benchmark_indices.csv"
}

print("\n--- Loading tables into SQLite ---\n")
total_rows = 0
for table_name, filepath in tables.items():
    df = pd.read_csv(filepath)
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    total_rows += len(df)
    print(f"   {table_name:25s} → {len(df):>6} rows loaded")

print(f"\n Database saved  : data/db/bluestock_mf.db")
print(f" Total tables    : {len(tables)}")
print(f" Total rows      : {total_rows:,}")
print("\n" + "=" * 60)
print(" DATABASE LOAD COMPLETE")
print("=" * 60)