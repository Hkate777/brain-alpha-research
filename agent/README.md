# brain-alpha-researcher Agent

An agent derived from 58 tabulated WorldQuant BRAIN experiments (35 signal families) that reached Gold on the 7th submitted alpha and now has 10 ACTIVE alphas. Its purpose is to **stop you from repeating dead ends** and point to the structural lever that worked.

## What it encodes

- The 10 submitted alphas and their occupied signal space (so it can say "don't test reversal/cashflow/leverage/corr — guaranteed 0.9+ correlation" unless you swap the correlated leg's expression).
- The 35 signal families with measured Sharpe/Fitness/correlation — including the decay-VWAP and intraday `close/open` reversals that broke the 0.7 barrier.
- The Fitness formula and all submission gates.
- The 2023 regime shift lesson (strong IS ≠ submittable; TEST is decisive).
- The multi-leg mixing trap (3 legs raised correlation, not lowered it).
- Platform mechanics: Score, Gold, consultant path, why external data can't be injected.
- Browser automation quirks that cost hours.
- The honesty rule: when data says no solution exists, say so — don't promise "one more try".

## Install as a WorkBuddy Skill

Copy `SKILL.md` into a skills directory, and keep the referenced data files reachable at the relative paths it declares (`../data/`, `../research/`, `../NOTES.md`).

```
# User-level (all projects)
~/.workbuddy/skills/brain-alpha-researcher/
├── SKILL.md
├── data/         <- copy from repo root
├── research/     <- copy from repo root
└── NOTES.md      <- copy from repo root

# Or project-level
<workspace>/.workbuddy/skills/brain-alpha-researcher/
```

If you copy only `SKILL.md` without the referenced files, the agent loses its empirical grounding — it will still follow the workflow but cannot check the occupied-signal or falsified-family lists.

## Use directly as an agent prompt

Feed `SKILL.md` plus the referenced files listed below as the system prompt to any LLM agent. The instructions are self-contained and tool-agnostic.

## Files (single source of truth — no duplicates)

| Referenced by SKILL.md | Lives in repo root | Purpose |
|---|---|---|
| `../data/submitted-alphas.md` | `data/submitted-alphas.md` | 10 submitted alphas, reproducible config table |
| `../research/signal-families.md` | `research/signal-families.md` | 35 families with measured results + breakthrough |
| `../data/experiments.csv` | `data/experiments.csv` | 58 experiments, 11 columns, no BOM |
| `../research/consultant-path.md` | `research/consultant-path.md` | Score, Gold, consultant unlock path |
| `../research/fitness-and-gates.md` | `research/fitness-and-gates.md` | Fitness formula and submission gates |
| `../research/self-correlation-analysis.md` | `research/self-correlation-analysis.md` | Self-correlation diagnosis |
| `../research/regime-shift-2023.md` | `research/regime-shift-2023.md` | 2023 regime shift |
| `../research/official-docs-notes.md` | `research/official-docs-notes.md` | Official scoring rules, Test Period, trade_when, course catalog |
| `../research/tutorial-notes.md` | `research/tutorial-notes.md` | Interactive tutorial answers and UI mechanics |
| `../NOTES.md` | `NOTES.md` | UI and browser automation lessons |

`agent/` holds no data copies. All empirical content lives in `data/` and `research/`.

## Design philosophy

Most alpha research agents try to generate ideas. This one tries to **eliminate bad ideas early** and identify the structural lever. In a saturated factor space, the highest-value action is telling the user "that path is measured and dead — here's why", and pointing to the one untried structural change (swapping the correlated leg's expression) rather than another 2-minute parameter tweak.

With Gold reached, the next frontier it points to: **Consultant tier → new regions (CHN/ASI) + 400k fields**, where a new alpha is naturally orthogonal to the USA book.
