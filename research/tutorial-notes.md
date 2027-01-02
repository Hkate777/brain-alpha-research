# Interactive Tutorial Notes (BRAIN Simulate Panel)

Notes from the platform's built-in **interactive tutorial** on `/simulate` (6 chapters), distinct from the 6 YouTube Learn2Quant video courses (30 lessons / ~99 min). Tutorial progress is tracked server-side; it does **not** award Challenge Score.

## Chapter 1 of 6 — Basics (7/7 complete)

| Task | Requirement | Example / answer |
|---|---|---|
| 1 | Simulate a simple return reversal | `-returns` |
| 2 | Cross-sectional rank | `rank(-returns)` |
| 3 | Simulate any alpha | any valid expression |
| 4 | Set Neutralization = None | Settings → Neutralization `None` → Apply |
| 5 | Neutralization = Market, Decay ≥ 3 | Settings → `Market`, Decay `4` → Apply |
| 6 | Simulate any alpha | any valid expression |
| 7 | Use a field other than `returns` | any other data field |

## Chapter 2 of 6 — PV Alphas (6/6 complete)

| Task | Requirement | Official answer / note |
|---|---|---|
| 1–3 | Price-volume constructs | `rank(ts_delta(close,5))`, `rank(ts_mean(vwap/close,20))`, etc. |
| 4 | Count positive-return days over 250d | `rank(ts_sum(returns>0?1:0,250))` |
| 5 | Gate with `trade_when` and `positive_days` | `positive_days=ts_sum(returns>0?1:0,250); trade_when(volume>adv20,positive_days,-1)` |
| 6 | Create and **Submit** a submittable alpha | initially `iYlren8X` (8 PASS, Sharpe 1.83 / Fitness 1.64 / TEST 2023 1.05); in the **2026-12-28 reset cycle** solved again with `-rank(ts_decay_linear(close/vwap,40)) + 1.5*rank(sales/assets)` → `RRKjYag` (10th ACTIVE, 8 PASS, Sharpe 1.45 / Returns 8.76% / Turnover 11.06%, 2027-01-02 EST). Asset turnover `sales/assets` broke self-correlation <0.7 after ~20 failed candidates; see `../research/self-correlation-analysis.md`. |

## Chapter 3 of 6 — Fundamental Alphas (6/6 complete)

| Task | Requirement | Official answer |
|---|---|---|
| 1 | Balance-sheet fields `assets` / `equity` / `debt` | `equity/assets` |
| 2 | Compare `operating_income` with market cap `cap` | `operating_income/cap` |
| 3 | Compare `ebitda` with Enterprise Value | `ebitda/enterprise_value` |
| 4 | Compare OEY using `ts_rank()` | `ts_rank(operating_income/cap,250)` |
| 5 | Simulate on a different universe (TOP1000 / TOP500 / TOP200) | Settings → Universe `TOP500`, simulate `# TOP500` + `ts_rank(operating_income/cap,250)` |
| 6 | Create and **Submit** a new submittable alpha (also check other delay/universe) | solved with `-rank(ts_decay_linear(close/open,10)) + rank(operating_income/equity)` → `pwGJmlb` (9th ACTIVE, 2026-12-25 EST). Replacing `/enterprise_value` with the ROE leg `operating_income/equity` broke self-correlation >0.7 |

### Chapter 3 task 6: failed candidates (do not repeat)

| Expression | Blocker |
|---|---|
| `-rank(ts_decay_linear(close/open,10)) + rank(ebitda/enterprise_value)` | self-correlation 0.8272 |
| `-rank(ts_decay_linear(vwap/open,10)) + rank(ebitda/enterprise_value)` | self-correlation 0.8184 |
| `-rank(ts_decay_linear(vwap/open,10)) + rank(debt/equity)` | self-correlation 0.8560 |
| `-rank(ts_zscore(close/open,20)) + rank(debt/enterprise_value)` | Fitness 0.72 (Turnover 42.63%) |
| `-rank(ts_decay_linear(close/open,20)) + rank(debt/enterprise_value)` | launched, result unobserved (session interrupt) |
| `-rank(ts_decay_linear(close/open,10)) + rank(debt/enterprise_value)` on **USA / D0 / TOP3000** | TRAIN Sharpe 1.54 / Fitness 1.28 / Turnover 24.14%; TEST 2023 Sharpe 0.86 / Fitness 0.49 → `Needs Improvement`, Check Submission disabled |

**Resolution:** swap the value leg to `rank(operating_income/equity)` (ROE). That produced `pwGJmlb` (9th ACTIVE alpha, 2026-12-25 EST, 8 PASS) and cleared Chapter 3 task 6. `/enterprise_value` and `/cap` are occupied; delay 0 does **not** rescue the debt/EV expression.

## Chapter 4 of 6 — Option Alphas (2/4 complete, previous cycle)

| Task | Requirement | Official answer |
|---|---|---|
| 1 | Rank call implied volatility | `rank(implied_volatility_call_120)` |
| 2 | Call-put IV difference | `implied_volatility_call_120 - implied_volatility_put_120` |
| 3 | Bucket cap and neutralize | `lv_difference = implied_volatility_call_120 - implied_volatility_put_120; cap_group = bucket(rank(cap),range="0,1,0.1"); group_neutralize(lv_difference,cap_group)` |
| 4 | remaining task | see tutorial panel |

**Cycle reset (observed 2026-12-28):** the platform replaced/reset the interactive tutorial to `Chapter 1 of 6: BRAIN Basics (0/7)` with a new "Tutorial Checks" panel that explicitly lists satisfied/failed checks (e.g. "Use 'returns' data field", "Using redundant data field ..."). Prior chapter progress no longer displays, though all 9 ACTIVE alphas and Gold status persist.

**Important:** the tutorial checker matches specific fields/expressions/settings, not just "any alpha containing debt" or "any submission". Use the official answer when present.

### `trade_when` semantics (official)
`trade_when(event_condition, alpha_expression, -1)`:
- exit condition true → position = NaN (flat)
- exit false, event true → position = `alpha_expression`
- both false → hold previous day's position

Primary effect: **reduces turnover**, not signal structure. Our empirical test confirmed it did not fix self-correlation (see `official-docs-notes.md` §3).

## Submission criteria (USA D1) — tutorial lesson "关于 Alpha 提交标准"

BRAIN requires every alpha to pass performance checks before entering the alpha pool: Sharpe ≥ 1.25, Fitness ≥ 1.0, Turnover 1–70%, self-correlation < 0.7, production correlation < 0.7. See `fitness-and-gates.md` for the formula and empirical details.

## UI mechanics learned

- **Tutorial mode** is a top-right tab (`CODE / RESULTS / LEARN / DATA / TUTORIAL`). When active, expressions are checked against the current tutorial step; it can be exited and re-entered at any time without losing progress.
- **Re-simulating an already-ACTIVE alpha** disables `Check Submission` and `Submit Alpha` — duplicate submissions are blocked by the platform. Tutorial step 6 therefore requires a genuinely new expression.
- **Test Period** (e.g. 1y 0m) hides overall stats/test-period metrics by default; use `Show test period` before `Check Submission`.
- Correct official expressions for tasks 4 and 5 are recorded above to avoid re-deriving them.

## Cross-reference

Empirical experiment data stays in `../data/experiments.csv`; occupied signal space stays in `../data/submitted-alphas.md`. This file documents only platform tutorial content and UI mechanics.
