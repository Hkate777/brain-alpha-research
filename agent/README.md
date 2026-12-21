# brain-alpha-researcher Agent

An agent derived from 30 tabulated WorldQuant BRAIN experiments (16 signal families). Its purpose is not to generate more failed experiments — it is to **stop you from repeating them** and point to what actually can work.

## What it encodes

- The 6 submitted alphas and their occupied signal space (so it can say "don't test reversal/cashflow/leverage/corr — guaranteed 0.9+ correlation").
- The 16 signal families already falsified, with measured Sharpe/Fitness/correlation for each.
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
| `../data/submitted-alphas.md` | `data/submitted-alphas.md` | 6 submitted alphas, reproducible config table |
| `../research/signal-families.md` | `research/signal-families.md` | 16 families with measured results |
| `../data/experiments.csv` | `data/experiments.csv` | 30 experiments, 11 columns, no BOM |
| `../research/consultant-path.md` | `research/consultant-path.md` | Score, Gold, consultant unlock path |
| `../research/fitness-and-gates.md` | `research/fitness-and-gates.md` | Fitness formula and submission gates |
| `../research/self-correlation-analysis.md` | `research/self-correlation-analysis.md` | Self-correlation diagnosis |
| `../research/regime-shift-2023.md` | `research/regime-shift-2023.md` | 2023 regime shift |
| `../NOTES.md` | `NOTES.md` | UI and browser automation lessons |

`agent/` holds no data copies. All empirical content lives in `data/` and `research/`.

## Design philosophy

Most alpha research agents try to generate ideas. This one tries to **eliminate bad ideas early**. In a saturated factor space with 6 submitted alphas occupying the obvious signals, the highest-value action is telling the user "that path is measured and dead — here's why" instead of running another 2-minute simulation that ends in self-correlation 0.95.

The one genuinely open path it points to: **Consultant tier → new regions (CHN/ASI) + 400k fields**, where a new alpha is naturally orthogonal to the USA book.
