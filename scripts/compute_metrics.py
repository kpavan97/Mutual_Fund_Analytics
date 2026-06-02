import pandas as pd
import numpy as np

print("=" * 60)
print("BLUESTOCK FINTECH — COMPUTE PERFORMANCE METRICS")
print("=" * 60)

nav = pd.read_csv("data/processed/clean_nav_history.csv", parse_dates=['date'])
nav = nav.sort_values(['amfi_code', 'date'])
nav['daily_return'] = nav.groupby('amfi_code')['nav'].pct_change()

print(f"\nFunds to process: {nav['amfi_code'].nunique()}")
print("Computing metrics...\n")

metrics = []
for code, grp in nav.groupby('amfi_code'):
    ret = grp['daily_return'].dropna()
    if len(ret) < 30:
        continue

    ann_ret  = (1 + ret).prod() ** (252 / len(ret)) - 1
    std      = ret.std() * np.sqrt(252)
    sharpe   = (ann_ret - 0.065) / std if std > 0 else 0
    downside = ret[ret < 0].std() * np.sqrt(252)
    sortino  = (ann_ret - 0.065) / downside if downside > 0 else 0
    cum      = (1 + ret).cumprod()
    max_dd   = ((cum / cum.cummax()) - 1).min()
    var_95   = np.percentile(ret, 5)
    cvar_95  = ret[ret <= var_95].mean()

    metrics.append({
        'amfi_code':         code,
        'annualised_return': round(ann_ret * 100, 2),
        'std_dev_pct':       round(std * 100, 2),
        'sharpe_ratio':      round(sharpe, 3),
        'sortino_ratio':     round(sortino, 3),
        'max_drawdown_pct':  round(max_dd * 100, 2),
        'var_95_pct':        round(var_95 * 100, 4),
        'cvar_95_pct':       round(cvar_95 * 100, 4)
    })
    print(f"   {code} | Return: {ann_ret*100:.1f}% | Sharpe: {sharpe:.2f} | MaxDD: {max_dd*100:.1f}%")

df = pd.DataFrame(metrics)
df.to_csv("data/processed/computed_metrics.csv", index=False)

print(f"\n Saved: data/processed/computed_metrics.csv")
print(f" Total funds computed: {len(df)}")
print("\nTop 5 by Sharpe Ratio:")
print(df.nlargest(5, 'sharpe_ratio')[['amfi_code','annualised_return','sharpe_ratio','max_drawdown_pct']].to_string())
print("\n" + "=" * 60)
print("METRICS COMPUTATION COMPLETE")
print("=" * 60)