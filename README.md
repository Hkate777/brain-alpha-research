# WorldQuant BRAIN Alpha Research Archive

> A research log of systematic alpha factor exploration on WorldQuant BRAIN (USA / TOP3000 / D1).
> Period: 2026-11-30 → 2027-01-02 · 35 signal families · 58 tabulated experiments · **10 submitted alphas (Gold reached)**.
> All counts are reproducible: `wc -l data/experiments.csv` → 59 lines (1 header + 58 data rows); `python -c "import csv; print(len({r['family'] for r in csv.DictReader(open('data/experiments.csv'))}))"` → 35.

## What this repo is

This is an **empirical research archive**. It documents a systematic hunt for a 7th alpha to cross the `10,000` Challenge Score threshold (Gold Level → Research Consultant invitation). **The 7th alpha was submitted on 2026-12-22 EST (`gJgLLY7e`, 8/8 checks pass)** after discovering that swapping the *reversal leg* to a decay-VWAP expression decouples from the 3 submitted close-reversal alphas. The archive retains all failed paths, methodology, and platform mechanics.

## Key findings at a glance

| Finding | Detail |
|---|---|
| Fitness formula | `Sharpe × sqrt(|Returns| / max(Turnover, 0.125))` — empirically verified |
| Hard submission gates | Sharpe ≥ 1.25, Fitness ≥ 1.0, Turnover 1–70%, self-correlation < 0.7 |
| Signal crowding is the real wall | Before the breakthrough, every high-Sharpe candidate (1.7–2.0) correlated ≥ 0.9 with the 6 submitted alphas |
| Orthogonal signals are weak | Volume reversal, low-vol, quality, momentum, options, news sentiment — all failed |
| 2023 regime shift | Value/mean-reversion factors that work 2019–2022 went negative in 2023 hold-out |
| Underutilized fields | Zero quota cost, but no predictive power — that's *why* they're underutilized |
| Multi-leg mixing fails | Adding a 3rd leg raised self-correlation 0.77 → 0.89 (signals become more "mainstream") |
| **The breakthrough** | **Swapping the reversal leg, not the value leg**: `ts_decay_linear(close/vwap,10)` broke correlation with the 3 close-reversal alphas. Plain `ts_delta(vwap,10)` got 0.7326; decay-VWAP passed <0.7. A second decoupling via intraday `close/open` produced the 8th ACTIVE alpha (`iYlren8X`, Sharpe 1.83 / Fitness 1.64 / TEST 2023 1.05). A third via the ROE value leg `operating_income/equity` produced the 9th (`pwGJmlb`, 2026-12-25 EST). |

Final state: **Gold reached — 11,172 / 10,000 Score, 10 ACTIVE alphas, Rank 19,003 (Gold verified 2026-12-23 16:00 Beijing; 9th alpha 2026-12-25 EST; 10th alpha `RRKjYag` 2027-01-02 EST via `sales/assets`). Research Consultant invitation received; Workday questionnaire submitted and under review (2026-12-28).** Next step: contract → background check.

## Repository structure

```
.
├── README.md                          # this file
├── research/
│   ├── fitness-and-gates.md           # Fitness formula, thresholds, submission mechanics
│   ├── signal-families.md             # 35 families tested, with results
│   ├── self-correlation-analysis.md   # the central blocker, diagnosed
│   ├── regime-shift-2023.md           # why 2019-2022 alphas died in 2023
│   ├── consultant-path.md             # how to actually unlock new data/regions
│   ├── official-docs-notes.md         # distilled official Learn documentation
│   └── tutorial-notes.md              # interactive tutorial tasks & UI mechanics
├── data/
│   ├── experiments.csv                # 58-row experiment log (single source of truth)
│   └── submitted-alphas.md            # 10 ACTIVE alphas, reproducible config table
├── agent/
│   ├── SKILL.md                       # derived agent — references ../data and ../research
│   └── README.md                      # install / usage
└── NOTES.md                           # platform UI quirks, browser automation lessons
```

**Single source of truth:** empirical data lives only in `data/` and `research/`. The `agent/` directory holds no data copies — it references the above files by relative path.

## Reproduce / extend

If you want to continue this research, read in this order:
1. `research/fitness-and-gates.md` — know the scoring rules.
2. `data/submitted-alphas.md` — know which signal sources are occupied.
3. `research/self-correlation-analysis.md` — understand why "just find a high Sharpe" doesn't work.
4. `research/consultant-path.md` — the only real way out (new regions + 400k fields).

## License & disclaimer

Research notes for educational purposes. No investment advice. WorldQuant BRAIN is a trademark of WorldQuant, LLC. Alpha expressions are published for research documentation; filling the platform with copied public formulas raises correlation and defeats the purpose.
