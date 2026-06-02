-- 1. Top 10 funds by Sharpe Ratio
SELECT scheme_name, fund_house, sharpe_ratio, return_3yr_pct, alpha
FROM fact_performance
ORDER BY sharpe_ratio DESC LIMIT 10;

-- 2. Average NAV per fund (all time)
SELECT amfi_code, ROUND(AVG(nav), 2) as avg_nav, 
       ROUND(MIN(nav), 2) as min_nav, ROUND(MAX(nav), 2) as max_nav
FROM fact_nav
GROUP BY amfi_code
ORDER BY avg_nav DESC;

-- 3. Total SIP inflow by year
SELECT SUBSTR(month, 1, 4) as year, 
       ROUND(SUM(sip_inflow_crore), 2) as total_sip_crore
FROM fact_sip
GROUP BY year ORDER BY year;

-- 4. Transaction amount by state
SELECT state, COUNT(*) as num_transactions, 
       ROUND(SUM(amount_inr)/100000, 2) as total_amount_lakh
FROM fact_transactions
GROUP BY state ORDER BY total_amount_lakh DESC;

-- 5. Funds with expense ratio under 1%
SELECT scheme_name, fund_house, expense_ratio_pct, category
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

-- 6. SIP vs Lumpsum vs Redemption split
SELECT transaction_type, 
       COUNT(*) as count,
       ROUND(SUM(amount_inr)/10000000, 2) as total_crore
FROM fact_transactions
GROUP BY transaction_type;

-- 7. AUM by fund house (latest)
SELECT fund_house, ROUND(MAX(aum_lakh_crore), 2) as latest_aum_lakh_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY latest_aum_lakh_crore DESC;

-- 8. Average SIP amount by age group
SELECT age_group, 
       COUNT(*) as num_sips,
       ROUND(AVG(amount_inr), 2) as avg_sip_amount
FROM fact_transactions
WHERE transaction_type = 'Sip'
GROUP BY age_group ORDER BY age_group;

-- 9. Fund count by risk category
SELECT risk_category, COUNT(*) as num_funds
FROM dim_fund
GROUP BY risk_category;

-- 10. Top 5 funds by max drawdown (most stable)
SELECT scheme_name, fund_house, max_drawdown_pct, sharpe_ratio
FROM fact_performance
ORDER BY max_drawdown_pct DESC LIMIT 5;