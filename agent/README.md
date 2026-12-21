# brain-alpha-researcher Agent

An agent derived from 60+ real WorldQuant BRAIN simulations. Its purpose is not to generate more failed experiments — it is to **stop you from repeating them** and point to what actually can work.

## What it encodes

- The 6 submitted alphas and their occupied signal space (so it can say "don't test reversal/cashflow/leverage/corr — guaranteed 0.9+ correlation").
- The 20+ signal families already falsified, with measured Sharpe/Fitness/correlation for each.
- The Fitness formula and all submission gates.
- The 2023 regime shift lesson (strong IS ≠ submittable; TEST is decisive).
- The multi-leg mixing trap (3 legs raised correlation, not lowered it).
- Platform mechanics: Score, Gold, consultant path, why external data can't be injected.
- Browser automation quirks that cost hours.
- The honesty rule: when data says no solution exists, say so — don't promise "one more try".

## Install as a WorkBuddy Skill

Copy `SKILL.md` and `references/` into your skills directory:

```
# User-level (all projects)
~/.workbuddy/skills/brain-alpha-researcher/

# Or project-level
<workspace>/.workbuddy/skills/brain-alpha-researcher/
```

Then the skill is available in any session via the skill catalog.

## Use directly as an agent prompt

Alternatively, feed `SKILL.md` + `references/*` as the system prompt to any LLM agent. The instructions are self-contained and tool-agnostic.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Main agent instructions — decision workflow, rules, honesty policy |
| `references/occupied-signals.md` | The 6 submitted alphas and occupied signal space |
| `references/failed-families.md` | 20+ families with measured results |
| `references/experiment-log.csv` | 30+ key experiments in structured form |
| `references/platform-mechanics.md` | Score, Gold, consultant unlock path |

## Design philosophy

Most alpha research agents try to generate ideas. This one tries to **eliminate bad ideas early**. In a saturated factor space with 6 submitted alphas occupying the obvious signals, the highest-value action is telling the user "that path is measured and dead — here's why" instead of running another 2-minute simulation that ends in self-correlation 0.95.

The one genuinely open path it points to: **Consultant tier → new regions (CHN/ASI) + 400k fields**, where a new alpha is naturally orthogonal to the USA book.
