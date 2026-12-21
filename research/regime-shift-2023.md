# The 2023 Regime Shift

## The pattern we observed

Every candidate with strong 2019–2022 IS performance collapsed in the 2023 TEST period:

| Candidate | TRAIN Sharpe | TEST 2023 Sharpe |
|---|---|---|
| corr30 family | 1.15–1.19 | negative |
| `rank(est_eps/close)` | 1.16 | -0.41 |
| `group_rank(est_eps/close)` | 1.22 | -0.41 |
| Reversal + debt | 1.69 | 0.94 |
| 3-leg lowvol | 1.62 | 0.55 |

## External validation (public case studies)

A public case (`stevesojan/alphalab-nse`, US TOP3000, 2019–2022 IS, 2023 hold-out) documented the exact剧本:
- `ts_rank(fn_liab_fair_val_l1_a,252)` window scan: IS Sharpe 0.95 → 1.69 (111 days)
- Add `group_rank(...,subindustry)`: IS 1.74, passed 7/8 checks
- **2023 hold-out: -0.47** (the field was used by 23,589 alphas)

This matches our corr30 family failure precisely. It is not an anomaly — it is what happens when a mature fundamental factor gets mined out.

## 2023 factor environment (Two Sigma / Wilshire statistics)

- Best 2023 factors: **value + momentum**
- Mean reversion failed after 2023 (RSI(2): IS 1.90 → hold-out ~0)
- Trend-following EMA20/200: IS -0.03 → hold-out 1.21 (regime shift)
- Momentum came mainly from Mega Cap tech; size neutral; quality weak in Q4
- Value should be expressed industry-neutral (relative value), not raw long

## Practical lesson

A strong IS Sharpe on 2019–2022 is **not sufficient**. Always:
1. Click "Show test period" and read TEST (2023) Sharpe/Fitness separately.
2. Require TEST Sharpe > 0 and Fitness > 0.
3. Split PnL into early (2019–21) and recent (2022–23) to see which signals are fading.
4. Prefer signals with a plausible 2023 economic story (value/momentum) over pure statistical reversal.

## The trap we fell into

We spent days tuning IS Sharpe on the corr30 family (1.15 → 1.19) when the family was already dead in 2023. Parameter tuning cannot fix a regime shift. When TEST is negative, abandon the family — do not tune it.
