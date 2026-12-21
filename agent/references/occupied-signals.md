# The 6 ACTIVE Submitted Alphas

These define the occupied signal space. Any new alpha must be orthogonal to all of them.

| # | Alpha ID | Expression | Signal family | Submitted |
|---|---|---|---|---|
| 1 | `blr31VaK` | `-rank(ts_av_diff(close,10)) + rank(cashflow_op/cap)` | Reversal + cash flow | ~2026-12-17 |
| 2 | `2rGYq618` | `rank(-ts_corr(close,volume,30)) * (rank(assets/cap) + 0.6*rank(liabilities/cap))` | Corr30 + leverage | earlier |
| 3 | `ZYc9P3Nd` | `rank(liabilities/assets) - 0.5*rank(ts_corr(close,volume,10))` | Leverage + corr10 | 2026-12-03 (Sharpe 2.02 / Fit 1.55) |
| 4 | `3qGew8Q6` | `rank(liabilities/assets)` | Pure leverage | 2026-11-30 |
| 5 | `A1LzmV2d` | `-1*(group_rank(ts_delta(close,5),subindustry) + group_rank(ts_delta(close,10),subindustry) + ...)` | Group-rank reversal | 2026-11-25 |
| 6 | `rK0gG7go` | `-1*(rank(ts_delta(close,5)) + rank(ts_delta(close,10)) + rank(ts_delta(close,20)) + rank(ts_delta(close,60)))` | Multi-window reversal | 2026-11-25 |

## Occupied signal map

- **Price reversal**: fully occupied (plain, group_rank, multi-window, ts_av_diff)
- **Cash flow**: occupied
- **Leverage**: heavily occupied (3 alphas)
- **Price-volume correlation**: occupied (corr10, corr30)

## Unoccupied (tested, all failed)

- Momentum (all windows) — no predictive power in TOP3000
- Volume reversal — no predictive power
- Low volatility — no predictive power
- Quality / profitability — no predictive power
- Analyst estimate revision — insufficient Sharpe / TEST failure
- Option P/C ratio & breakeven — no predictive power
- Model underutilized fields — no predictive power (zero quota cost)
- News sentiment — no predictive power (sparse, event-driven)

## Unoccupied (NOT tested, needs new access)

- Insider transactions
- Options implied volatility surface
- Non-USA regions (CHN / ASI / EUR) — requires Consultant tier
