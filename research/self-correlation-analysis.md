# Self-Correlation: The Central Blocker

## What it is

Self-correlation = PnL correlation between your candidate alpha and your already-submitted alphas. Gate: **< 0.7**. If above, you need Sharpe ≥ 10% higher than the correlated alpha to escape.

## The original 6 submitted alphas and their signal footprint (before alpha #7)

| ID | Expression | Occupied signal |
|---|---|---|
| `blr31VaK` | `-rank(ts_av_diff(close,10)) + rank(cashflow_op/cap)` | Reversal + cash flow |
| `2rGYq618` | `rank(-ts_corr(close,volume,30)) * (rank(assets/cap) + 0.6*rank(liabilities/cap))` | Corr30 + leverage |
| `ZYc9P3Nd` | `rank(liabilities/assets) - 0.5*rank(ts_corr(close,volume,10))` | Leverage + corr10 |
| `3qGew8Q6` | `rank(liabilities/assets)` | Pure leverage |
| `A1LzmV2d` | `-1*(group_rank(ts_delta(close,5),subindustry) + group_rank(ts_delta(close,10),subindustry) + ...)` | Group-rank reversal |
| `rK0gG7go` | `-1*(rank(ts_delta(close,5)) + rank(ts_delta(close,10)) + rank(ts_delta(close,20)) + rank(ts_delta(close,60)))` | Multi-window reversal |

Occupied space: **price reversal (every form), cash flow, leverage, price-volume correlation.**

## Correlation measurements obtained

| Candidate | Self-correlation |
|---|---|
| Reversal + cashflow (window 8/9) | 0.9957 / 0.9999 |
| Reversal + est_eps/close | 0.9474 |
| Reversal + debt 0.5 weight | 0.8162 |
| Volume reversal (N1JWrZPg) | 0.806 |
| Reversal + debt (best) | **0.7667** |
| group_rank reversal + debt | 0.7622 |
| 3-leg reversal+debt+lowvol | 0.8936 |
| Reversal + debt, Industry neutralization | 0.9841 |

## Diagnosis

- **Cash flow leg is the worst offender** — it is byte-for-byte identical to submitted `blr31VaK`.
- **Debt leg is the least bad** — 0.7667, only 0.067 above the gate. It collides with the 3 leverage alphas.
- **Reversal leg collides with 3 reversal alphas** — unavoidable in this account.
- **Industry neutralization is catastrophic** (0.9841) — it aligns with the submitted alphas' neutralization. Subindustry is mandatory.
- **group_rank on the reversal leg did not help** — the collision source is the debt/leverage leg, not the reversal leg.

## Resolution: swap the correlated leg's expression (2026-12-22)

The wall was broken by identifying **which leg** collided and changing its mathematical expression, not by changing the value leg or adding legs:

| Reversal expression | Self-correlation |
|---|---|
| `ts_av_diff(close,10)` | 0.7667 |
| `ts_delta(vwap,10)` | **0.7326** |
| `ts_decay_linear(close/vwap,10)` | **< 0.7 → 8 PASS** |

Submitted as `gJgLLY7e` (paired with `rank(debt/enterprise_value)`): Sharpe 1.70 / Fitness 1.41 / TEST 2023 0.58.

Why it worked: all 3 submitted reversal alphas used `close`, so VWAP-deviation decay reversal occupied a structurally different region of signal space. Conversely, changing the **value** leg never worked because `/cap` and `cashflow_op/cap` collided with the other alphas (0.865–0.9999).

## Why the escape hatch doesn't work

The 10%-Sharpe-better exemption requires beating the correlated alpha by 10%. Our best candidates:
- Sharpe 1.98 (est_eps/close) — correlation 0.9474, still rejected.
- Sharpe 1.78 (group_rank reversal+debt) — correlation 0.7622, still rejected.

The correlated submitted alphas are themselves strong; the 10% margin was never achievable.

## Live correlation panel limitation

The Correlation panel shows `Maximum` / `Minimum` as "-" for regular users — you cannot see *which* submitted alpha correlates. Only the aggregate self-correlation number from the Check Submission FAIL row is available.

## Practical rule

Before spending a submission, run Check Submission. If the FAIL row says self-correlation > 0.7, the alpha is dead unless Sharpe is dramatically higher. Never assume a new expression is orthogonal — measure it.
