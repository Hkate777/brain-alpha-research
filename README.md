# WorldQuant BRAIN Alpha Research Archive

> A research log of systematic alpha factor exploration on WorldQuant BRAIN (USA / TOP3000 / D1).
> Period: 2026-11-30 → 2026-12-21 · 16 signal families · 30 tabulated experiments · 6 submitted alphas.
> All counts are reproducible: `wc -l data/experiments.csv` → 31 lines (1 header + 30 data rows); `python -c "import csv; print(len({r['family'] for r in csv.DictReader(open('data/experiments.csv'))}))"` → 16.

## What this repo is

This is an **empirical research archive**, not a winning strategy. It documents a systematic attempt to submit a 7th alpha to reach the `10,000` Challenge Score threshold (Gold Level → Research Consultant invitation). The 7th alpha was never found — the signal space under the account's constraints was exhausted. The value here is the **negative results, methodology, and platform mechanics** that were learned along the way.

## Key findings at a glance

| Finding | Detail |
|---|---|
| Fitness formula | `Sharpe × sqrt(|Returns| / max(Turnover, 0.125))` — empirically verified |
| Hard submission gates | Sharpe ≥ 1.25, Fitness ≥ 1.0, Turnover 1–70%, self-correlation < 0.7 |
| Signal crowding is the real wall | Every high-Sharpe candidate (1.7–2.0) correlated ≥ 0.9 with the 6 submitted alphas |
| Orthogonal signals are weak | Volume reversal, low-vol, quality, momentum, options, news sentiment — all failed |
| 2023 regime shift | Value/mean-reversion factors that work 2019–2022 went negative in 2023 hold-out |
| Underutilized fields | Zero quota cost, but no predictive power — that's *why* they're underutilized |
| Multi-leg mixing fails | Adding a 3rd leg raised self-correlation 0.77 → 0.89 (signals become more "mainstream") |

Final state: **6 ACTIVE alphas, 9,359/10,000 Score (94%), Gold not reached.**

## Repository structure

```
.
├── README.md                          # this file
├── research/
│   ├── fitness-and-gates.md           # Fitness formula, thresholds, submission mechanics
│   ├── signal-families.md             # 16 families tested, with results
│   ├── self-correlation-analysis.md   # the central blocker, diagnosed
│   ├── regime-shift-2023.md           # why 2019-2022 alphas died in 2023
│   └── consultant-path.md             # how to actually unlock new data/regions
├── data/
│   ├── experiments.csv                # 30-row experiment log (single source of truth)
│   └── submitted-alphas.md            # 6 ACTIVE alphas, reproducible config table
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

## Next (planned, untested)

The self-correlation wall was diagnosed but never attacked with a selection algorithm. A generic greedy decorrelation pass (`|corr| <= 0.70` over the candidate pool, rank by |IC| first) is now in `tools/greedy_decorrelation.py` — **methodology port only, not yet run on real alpha returns**. Ported from `GF-creator-code/gp-factor-mining`; treat its output as [target] until it is [measured] on the 1,091-candidate set described in `research/self-correlation-analysis.md`.

## License & disclaimer

Research notes for educational purposes. No investment advice. WorldQuant BRAIN is a trademark of WorldQuant, LLC. Alpha expressions are published for research documentation; filling the platform with copied public formulas raises correlation and defeats the purpose.
