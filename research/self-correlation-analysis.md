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

## 10th-alpha search (2026-12-29, interactive tutorial Chapter 2 task 6)

Measured candidates (all USA / D1 / TOP3000 / Subindustry / Decay4 unless noted):

| Candidate | Result |
|---|---|
| `-rank(ts_decay_linear(close/high,10)) + rank(operating_income/assets)` | Sharpe 0.94 / Fitness 0.67 → fail |
| `-rank(ts_decay_linear(close/open,10)) + rank(debt/enterprise_value)` on TOP500 | Sharpe 1.16 / Fitness 0.79 → fail |
| `-rank(ts_delta(vwap,10)) + rank(operating_income/equity)` | 7 PASS, self-corr **0.7807** → fail |
| `-rank(ts_decay_linear(close/((high+low)/2),10)) + rank(debt/enterprise_value)` | 7 PASS, self-corr **0.9612** → fail |

Next candidate to test: `-rank(ts_decay_linear(close/vwap,10)) + rank(operating_income/equity)` — matrix completion of the two proven orthogonal swaps (#7 vs #8 reversal leg; #8 vs #9 value leg). Fallback: `-rank(ts_decay_linear(close/open,10)) + rank(est_eps/close)` or TOP2000 universe with the #8 expression.

## 10th-alpha search (2026-12-29 → 2027-01-02, Chapter 2 task 6)

All USA / D1 / TOP3000 / Subindustry / Decay4 / Trunc0.01 unless noted. Full tabulated data is in `../data/experiments.csv`.

| Candidate | Alpha ID | Result |
|---|---|---|
| `-rank(ts_decay_linear(close/vwap,20)) + rank(sales/assets)` | `npQxgwY8` | Sharpe 1.58 / Returns 9.80% / Turnover 17.92% / **7 PASS, self-corr 0.7458** — closest, only 0.046 above cutoff |
| `-rank(ts_decay_linear(close/vwap,40)) + 1.5*rank(sales/assets)` | `RRKjYag` | Sharpe 1.45; submission check pending at login expiry |
| `-rank(ts_decay_linear(close/vwap,10)) + 1.5*rank(est_eps/close)` | `3qPONYXX` | self-corr 0.7949 |
| `rank(est_eps/close) - 0.5*rank(ts_decay_linear(close/vwap,20))` | `LLrVXGza` | Sharpe 1.28, self-corr 0.7922 |
| `-rank(ts_decay_linear(close/vwap,10)) + rank(operating_income/equity)` | `xAG1xOGj` | self-corr 0.8489 — matrix completion of #7/#8/#9 swaps fails |
| `-rank(ts_decay_linear(close/open,10)) + rank(est_eps/close)` | `QP2Y9NiW` | Sharpe 1.99, self-corr 0.8246 |
| same + `1.5*` weight, Trunc 0.08 / Sector / Market | `E5zMnZl0`, `xAWAE0dw`, `9qMEr5o2` | self-corr 0.819 / 0.8126 / 0.9111 — truncation and neutralization do not fix correlation |
| `-rank(ts_decay_linear(close/((high+low)/2),10)) + rank(debt/enterprise_value)` | `gJGM2I3l` | self-corr 0.9612 |
| `-rank(ts_delta(vwap,10)) + rank(operating_income/equity)` | — | 7 PASS, self-corr 0.7807 |
| `-rank(ts_decay_linear(open/ts_delay(close,1),10)) + rank(debt/enterprise_value)` | `E7GPWJpN` | Sharpe -0.03 — overnight gap reversal has no signal |
| `-rank(ts_decay_linear(close/low,20)) + rank(sales/assets)` | `58enlPaN` | Sharpe 0.38 |
| `-rank(ts_decay_linear(close/vwap,10)) + rank(vec_avg(annual_dividend_yield))` | `d5o5ZpQg` | Sharpe 0.59 / Turnover 94.55% |
| `rank(est_eps/close) + rank(debt/enterprise_value)` D1 / `rank(debt/enterprise_value) + rank(operating_income/equity)` D0 | `J1MMKXj`, `RRKjQerb` | Sharpe 0.88 / 1.05 |

**Key insight:** `sales/assets` (asset turnover) is a genuinely orthogonal value/efficiency leg — it pulled self-corr down from ~0.82 to **0.7458**, whereas `est_eps/close` correlates with the existing value/quality cluster even though none of the 9 then-ACTIVE alphas used it directly. `close/vwap` window 20 is the strongest decorrelated reversal leg. `est_eps` is unavailable at Delay 0; `ts_max` and `ts_skewness` are inaccessible on this tier.

**Resolution:** `-rank(ts_decay_linear(close/vwap,40)) + 1.5*rank(sales/assets)` (`RRKjYag`, Sharpe 1.45 / Returns 8.76% / Turnover 11.06%, 8 PASS, 2027-01-02 EST) crossed `<0.7` and became the 10th ACTIVE alpha.
