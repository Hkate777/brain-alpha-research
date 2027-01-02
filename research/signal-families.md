# Signal Families Tested (35 families, 58 tabulated experiments)

Counts are reproducible from `../data/experiments.csv` (58 data rows, 35 unique `family` values).

All tests: USA / D1 / TOP3000 / Subindustry / Decay 4 / Trunc 0.01 unless noted.

## Occupied by the 6 original submitted alphas (AVOID these)

| Signal | Submitted expression |
|---|---|
| Price reversal (all forms) | `ts_delta(close,5/10/20/60)`, `ts_av_diff(close,10)`, `group_rank(ts_delta(close,N))` |
| Cash flow | `cashflow_op/cap` |
| Leverage | `liabilities/assets`, `assets/cap`, `liabilities/cap` |
| Price-volume correlation | `ts_corr(close,volume,10/30)` |

## Exhausted families — all failed

| Family | Best result | Verdict |
|---|---|---|
| Pure reversal (plain) | Sharpe 1.18 / Fitness 0.62 | Rejected (corr 0.99) |
| VWAP decay reversal | Sharpe 1.34 / Fitness 0.78 | Fitness < 1.0 |
| Reversal + cashflow | Sharpe 1.77–1.80 | **Self-corr 0.9999** (identical to submitted #1) |
| Reversal + debt/EV | Sharpe 1.69 / Fitness 1.43 | **Self-corr 0.7667** (best ever, still > 0.7) |
| Reversal + debt, 0.5 weight | Sharpe 1.67 | Self-corr 0.8162 (worse) |
| group_rank reversal + debt | Sharpe 1.78 / Fitness 1.40 | Self-corr 0.7622 |
| Reversal + est_eps/close | Sharpe 1.98 / Fitness 1.66 | Self-corr 0.9474 |
| group_rank(est_eps/close) | Sharpe 1.22 / Fitness 1.05 | Closest to gate, TEST 2023 negative |
| Reversal + est_eps revision | Sharpe 1.08 | Worse (growth leg drags) |
| Analyst EPS momentum | Sharpe 0.33 | Invalid |
| Pure momentum (60d) | Sharpe -0.85 | Invalid |
| Pure momentum (120d) | Sharpe -0.56 | Invalid |
| Pure momentum (252d) | Sharpe -0.15 | Invalid |
| Volume reversal | PnL collapsed -1000K | Invalid |
| Low volatility | Sharpe 0.26 | Invalid |
| Operating quality (OI/assets) | Sharpe 0.49 | Invalid |
| Option P/C ratio | Sharpe 0.36 / turnover 68% | Invalid |
| Option breakeven | Sharpe 0.11 | Invalid |
| Model underutilized (fscore_bfl_growth) | Sharpe -0.23 | Invalid |
| Model underutilized (multi_factor_accel) | Sharpe -1.02 | Invalid |
| News sentiment (Ravenpack) | Sharpe -0.02 | Invalid |
| 3-leg: reversal+debt+option | Sharpe 1.71 / Fitness 0.97 | Fitness < 1.0 |
| 3-leg: reversal+debt+lowvol | Sharpe 1.62 / Fitness 1.39 | **Self-corr 0.8936** (mixing RAISED correlation) |
| TOP1000 universe | Sharpe 1.16 | Signal dies on large caps |
| TOP500 universe | Sharpe 1.24 | Signal dies |

## The breakthrough (2026-12-22 EST)

`-rank(ts_decay_linear(close/vwap,10)) + rank(debt/enterprise_value)` → **8 PASS, submitted as `gJgLLY7e`, Sharpe 1.70 / Fitness 1.41 / TEST 0.58.**

The lever was **swapping the reversal leg to a decay-VWAP expression**, not the value leg. Progression:
- `ts_av_diff(close,10)` + debt → correlation 0.7667
- `ts_delta(vwap,10)` + debt → correlation 0.7326
- `ts_decay_linear(close/vwap,10)` + debt → **< 0.7 (PASS, `gJgLLY7e`)**
- `ts_decay_linear(close/open,10)` + debt → **< 0.7 (PASS, `iYlren8X`, Sharpe 1.83 / Fitness 1.64 / TEST 2023 1.05)** — second confirmation of the same lever: intraday `close/open` reversal decouples from both close-based and decay-VWAP reversals.
- `ts_decay_linear(close/open,10)` + `operating_income/equity` (ROE) → **< 0.7 (PASS, `pwGJmlb`, 2026-12-25 EST)** — third decoupling: an unoccupied *value* leg (ROE instead of `/enterprise_value` or `/cap`) solves self-correlation once the crowded denominator is removed.

## The central pattern

For most of the search, Sharpe and self-correlation were strongly positively correlated — high-Sharpe signals were crowded, low-correlation signals were weak. The escape was **structural decoupling of the correlated leg**: the 3 submitted reversal alphas all used `close`, so a VWAP-deviation decay reversal occupied a different region of signal space while keeping the debt value leg intact.

Changing the *value* leg (`cashflow`, `sales/cap`, `est_eps/close`) never worked: `/cap` denominators collided with 3 submitted alphas (0.865–0.9999). Changing the *reversal* leg worked.

## Multi-leg mixing is not a fix

The research literature says pairing strong+crowded with weak+unusual signals can reduce correlation. Tested here: adding a 3rd leg raised self-correlation from 0.7667 to 0.8936. More legs make the combined signal more "mainstream" — closer to the submitted pool. Do not assume 3 legs help; measure.

## What was NOT tested (may hold promise for a consultant with new regions)

- Insider transaction data
- Options implied volatility surface (beyond breakeven)
- Cross-sectional forecast/blend models from the Model category
- Non-USA regions (CHN, ASI, EUR) — requires consultant access
