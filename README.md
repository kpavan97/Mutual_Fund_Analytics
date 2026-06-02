# Bluestock Fintech — Mutual Fund Analytics Capstone

## Overview
End-to-end Mutual Fund Analytics Platform built for Bluestock Fintech internship.
Covers ETL pipeline, SQL database, EDA, performance metrics and Power BI dashboard.

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, SQLite, SQLAlchemy, Power BI, Git

## Data
- 10 datasets, 87,533 total rows
- 40 real mutual fund schemes
- 46,000 NAV records (Jan 2022 – May 2026)
- 32,778 investor transactions

## Folder Structure
- data/raw/         → original CSV datasets + live NAV files
- data/processed/   → cleaned datasets + computed metrics
- data/db/          → SQLite database (bluestock_mf.db)
- notebooks/        → Jupyter EDA notebook (10 charts)
- scripts/          → Python ETL and analytics scripts
- sql/              → SQL schema and 10 analytical queries
- dashboard/        → Power BI .pbix file
- reports/charts/   → all saved chart images

## How to Run
1. pip install -r requirements.txt
2. python scripts/data_ingestion.py
3. python scripts/data_cleaning.py
4. python scripts/load_to_db.py
5. python scripts/compute_metrics.py
6. python scripts/live_nav_fetch.py
7. cd notebooks && jupyter notebook

## API Used
mfapi.in — free AMFI NAV API, no authentication required

## Key Findings
- SBI MF is largest AMC with Rs.12.5 lakh crore AUM
- SIP inflows hit all-time high of Rs.31,002 crore in Dec 2025
- Total industry folios grew from 13.26 crore to 26.12 crore
- 92% of investor transactions are KYC verified