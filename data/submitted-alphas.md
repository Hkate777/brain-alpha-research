# The 10 ACTIVE Submitted Alphas (Reproducible)

These define the occupied signal space. Any new alpha must be orthogonal to all of them.

## Common configuration

All 10 were submitted under USA / TOP3000 / Fast Expression. Eight use the default settings below; #3 and #4 use the early deviations. Per-alpha details are in the table.

| Setting | Default | Early submissions |
|---|---|---|
| Region | USA | USA |
| Delay | 1 | 0 (alphas #3, #4) |
| Universe | TOP3000 | TOP3000 |
| Neutralization | Subindustry | Industry (alphas #3, #4) |
| Decay | 4 | 0 (alphas #3, #4) |
| Truncation | 0.01 | 0.08 (alphas #3, #4) |

## The alphas (10 as of 2027-01-02)

| # | Alpha ID | Expression | Signal family | Config / result |
|---|---|---|---|---|
| 1 | `blr31VaK` | `-rank(ts_av_diff(close,10)) + rank(cashflow_op/cap)` | Reversal + cash flow | D1 / TOP3000 / Subindustry / Decay4 / Trunc0.01 · submitted ~2026-12-17 |
| 2 | `2rGYq618` | `rank(-ts_corr(close,volume,30)) * (rank(assets/cap) + 0.6*rank(liabilities/cap))` | Corr30 + leverage | D1 / TOP3000 |
| 3 | `ZYc9P3Nd` | `rank(liabilities/assets) - 0.5*rank(ts_corr(close,volume,10))` | Leverage + corr10 | **D0 / TOP3000 / Industry / Decay0 / Trunc0.08** · 2026-12-03 · Sharpe 2.02 / Fitness 1.55 / Returns 13.92% / Turnover 23.51% / 8-of-8 checks |
| 4 | `3qGew8Q6` | `rank(liabilities/assets)` | Pure leverage | **D0 / TOP3000 / Industry / Decay0 / Trunc0.08** · 2026-11-30 |
| 5 | `A1LzmV2d` | `-1*(group_rank(ts_delta(close,5),subindustry) + group_rank(ts_delta(close,10),subindustry) + ...)` | Group-rank reversal | D1 / TOP3000 / Subindustry / Decay4 · 2026-11-25 · `...` = additional short-window group_rank reversal terms (truncated in source log) |
| 6 | `rK0gG7go` | `-1*(rank(ts_delta(close,5)) + rank(ts_delta(close,10)) + rank(ts_delta(close,20)) + rank(ts_delta(close,60)))` | Multi-window reversal | D1 / TOP3000 / Subindustry / Decay4 · 2026-11-25 |
| 7 | `gJgLLY7e` | `-rank(ts_decay_linear(close/vwap,10)) + rank(debt/enterprise_value)` | Decay-VWAP reversal + debt | **D1 / TOP3000 / Subindustry / Decay4 / Trunc0.01** · 2026-12-22 EST · Sharpe 1.70 / Fitness 1.41 / TEST 2023 Sharpe 0.58 / 8-of-8 checks. **The breakthrough alpha that reached Gold.** |
| 8 | `iYlren8X` | `-rank(ts_decay_linear(close/open,10)) + rank(debt/enterprise_value)` | Intraday reversal + debt | **D1 / TOP3000 / Subindustry / Decay4 / Trunc0.01** · 2026-12-24 · Sharpe 1.83 / Fitness 1.64 / Turnover 23.91% / Returns 19.19% / TEST 2023 Sharpe 1.05 / 8-of-8 checks. **Intraday `close/open` decouples from the 7 close/VWAP reversal alphas.** |
| 9 | `pwGJmlb` | `-rank(ts_decay_linear(close/open,10)) + rank(operating_income/equity)` | Intraday reversal + ROE | **D1 / TOP3000 / Subindustry / Decay4 / Trunc0.01** · 2026-12-25 EST · 8-of-8 checks. **Swapping the debt/EV value leg for ROE (`operating_income/equity`) broke self-correlation >0.7 and completed tutorial Chapter 3 task 6.** |
| 10 | `RRKjYag` | `-rank(ts_decay_linear(close/vwap,40)) + 1.5*rank(sales/assets)` | Decay-VWAP reversal + asset turnover | **D1 / TOP3000 / Subindustry / Decay4 / Trunc0.01** · 2027-01-02 EST · Sharpe 1.45 / Returns 8.76% / Turnover 11.06% / 8-of-8 checks. **Asset turnover (`sales/assets`) is the orthogonal leg that finally broke self-correlation <0.7; completed interactive tutorial Chapter 2 task 6.** |

## Reproduce one

1. Open `platform.worldquantbrain.com/simulate`, log in.
2. Settings → set Region / Delay / Universe / Neutralization / Decay / Truncation per row → **Apply**.
3. Paste expression → Simulate → read IS Summary.
4. **Do not re-submit.** These are already ACTIVE. Re-simulation is verification only; submitting an identical expression fails self-correlation at 1.0.

## Occupied signal map

- **Price reversal**: fully occupied (plain, group_rank, multi-window, ts_av_diff, decay-VWAP, intraday `close/open`)
- **Cash flow**: occupied
- **Leverage**: heavily occupied (3 alphas)
- **Price-volume correlation**: occupied (corr10, corr30)
- **Profitability / ROE**: occupied (`operating_income/equity`)
- **Asset turnover / efficiency**: occupied (`sales/assets` — #10, the orthogonal leg that broke the 0.7 barrier)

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

- Insider transaction data
- Options implied volatility surface
- Non-USA regions (CHN / ASI / EUR) — requires Consultant tier
