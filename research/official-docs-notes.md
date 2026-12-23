# Official BRAIN Learn / Documentation Notes

Distilled from the platform's own Learn documentation (Chinese UI, 2026-12-23), cross-checked against our 36 empirical experiments.

## 1. WorldQuant Challenge scoring (`discover-brain/challenge-help`)

Official rule verbatim (translated):

> "Individuals who score 10,000 points are eligible to receive an invitation for research consultant opportunities, subject to other conditions (e.g. residency in a country where the BRAIN consultant program operates). Gold and Silver users gain access to special training courses and videos via the Events page."

Scoring rules:
1. Score is based on the **quantity and quality** of alphas you submit (5-year in-sample performance).
2. Score also depends on the quantity and quality of alphas **other users submit that day** (relative scoring — not a fixed +1500/alpha).
3. Computed **per day (US Eastern Time)**, not per alpha.
4. Daily cap: **2,000 points**. Typically 1–2 alphas/day reaches the cap.
5. No negative points. Score never decreases.
6. Updates once daily at **03:00 US Eastern Time** (= 16:00 Beijing in winter / 15:00 in DST).
7. Levels: Bronze (>1,000), Silver (>5,000), **Gold (>10,000, strictly greater)**.

**Implication:** Course videos do NOT generate Challenge Score. Gold requires >10,000 strictly. Our 7th alpha (`gJgLLY7e`) was submitted 2026-12-22 EST; score was 9,359 before that, so >642 points needed to cross.

## 2. Test Period (`create-alphas/test-period`)

- Test Period lets you set an independent hold-out period separate from the IS period.
- Settings shown in official docs: Fast Expression / Equity / USA / TOP3000 / D1 / Subindustry / Decay 4 / Trunc 0.08 / Pasteurization On / Unit Handling Verify / NaN Handling Off / Test Period 0y 0m.
- Our practice: always check the 2023 TEST Sharpe/Fitness before running Check Submission. Multiple families (corr30, est_eps/close) had strong IS but negative TEST — a regime shift, not a tuning problem.

## 3. Conditional Operators (`discover-brain/intermediate-pack-part-3`)

`trade_when(Event_condition, Alpha_expression, -1)` semantics:
- If `exit_condition` is true → Alpha = NaN (no position).
- If `exit_condition` false and `event_condition` true → Alpha = Alpha_expression.
- If both false → Alpha = previous day's Alpha (hold same position).
- Primary use: reducing turnover.

Our empirical test: `trade_when(volume>adv20, [reversal+debt], -1)` lowered turnover from ~28% to 19.95% but raised self-correlation 0.7667 → 0.7733. Gate changed *turnover*, not *signal structure*. Do not expect `trade_when` to fix self-correlation.

## 4. Improving your Alpha (`discover-brain/intermediate-pack-part-2`)

- Use division with other data fields to normalize (e.g. `cashflow_op/cap`, `debt/enterprise_value`).
- Explore Price-Volume, Model, and Fundamental datasets.
- Adjust simulation settings (Decay, Truncation, Neutralization).
- **Empirical caveat we discovered:** `/cap` denominators collide heavily with submitted alphas (`assets/cap`, `liabilities/cap`, `cashflow_op/cap`). Normalizing by `cap` is convenient but crowded. `debt/enterprise_value` and decay-VWAP decoupling worked better.

## 5. Course catalog (6 courses, 30 lessons, ~99 min)

| Course | Lessons | Duration |
|---|---|---|
| Quantcepts | 19 | 28m 48s |
| Introduction to Quantitative Finance | 3 | 16m 56s |
| Alpha Examples by Data Category | 2 | 15m 53s |
| Alpha Examples by Idea type and Delay | 2 | 13m 30s |
| Combining Alphas and Risk Management | 2 | 14m 56s |
| Implementing Advanced Ideas on Brain | 2 | 9m 40s |

Video playback requires YouTube CDN, which is unreachable from mainland China networks (HTTP 000). Course completion is **not** a prerequisite for the consultant invitation; only the >10,000 threshold and residency/other platform conditions are.
