# Fitness Formula & Submission Gates

## The Fitness formula (empirically verified)

```
Fitness = Sharpe × sqrt( |Returns| / max(Turnover, 0.125) )
```

- `Returns` = annualized PnL / (book size ÷ 2)
- Turnover below 12.5% is floored at 12.5% — compressing turnover further gives **no** Fitness gain.
- Practical implication: to raise Fitness you need higher Sharpe/Returns, not lower turnover below the floor.

## Official submission gates (as of 2026-12)

| Gate | Threshold |
|---|---|
| Sharpe (IS) | ≥ 1.25 |
| Fitness | ≥ 1.0 |
| Turnover | 1% – 70% |
| Sub-universe Sharpe | must pass |
| Self-correlation | < 0.7 |
| Production correlation | < 0.7 |

## The self-correlation escape hatch

The failure message reads:

> `Self-correlation X is above cutoff of 0.7 and Sharpe not better by 10.0% or more.`

So an alpha with correlation > 0.7 **can** still pass if its Sharpe is ≥ 10% higher than the correlated submitted alpha. In practice this did not save us: our best candidates (Sharpe 1.7–2.0) still failed because the correlated alphas were stronger or the margin was insufficient.

## Delay 1 vs Delay 0

- **D1** (default): prior-day data. Gates ≈ Sharpe 1.25 / Fitness 1.0.
- **D0** (same-day): stricter gates (≈ Sharpe 2.69 / Fitness 1.5), and analyst fields (`est_eps`, etc.) are **unavailable** (look-ahead). Only use D0 if you have a genuinely intraday signal.

## Testing workflow that actually works

1. Set Region / Delay / Universe / Neutralization → **Apply**.
2. Enter expression → Simulate (use DOM click on the Simulate button; coordinate clicks can mis-hit the "+" new-tab button).
3. Read IS Summary: Period = TRAIN, then TEST, then IS.
4. Click **Show test period** → **Hide test period** (this toggles Check Submission from disabled to enabled).
5. Click **Check Submission** → open the IS Testing Status panel → expand the FAIL row to read the exact self-correlation value.
6. Only submit if **all 8 checks pass**.

## Tutorial mode annoyance

Tutorial mode reopens constantly. Reliable exit: RESULTS panel → "Give feedback?" area → **Exit tutorial mode** link → confirm **Exit**. Or toggle the top TUTORIAL tab grey and close the yellow banner X.

## UI quirk that cost hours

Browser extension coordinate clicks have a variable offset (~+8x, +40y on some panels). Use DOM node clicks for buttons; use coordinate clicks only after visually confirming the cursor lands on target.
