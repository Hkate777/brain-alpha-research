# Platform UI & Browser Automation Notes

Hard-won lessons from 38 tabulated simulations via browser automation. These cost hours — documented so you don't repeat them.

## Simulate button

- **Use DOM node click**, not coordinate click. Coordinate click at the button's position can mis-hit the "+" button that creates a new Simulation tab.
- After clicking, wait ~115s for the simulation. Read IS Summary, then TEST, then IS.

## Settings panel

- Open via Settings button (DOM click is reliable; coordinate click sometimes just highlights).
- Sequence to change a dropdown: click Settings → click dropdown center → **dropdown actually opens** (options appear) → click option → **click Apply**. Without Apply, nothing changes.
- Dropdown options do not respond to keyboard (Home/End/ArrowDown) — must click.
- Coordinate clicks have a variable offset (~+8x, +40y on some panels). Confirm cursor position visually.

## Show test period → Check Submission

- The Check Submission button stays disabled until you toggle: **Show test period** → **Hide test period**.
- Then Check Submission enables. Click it → IS Testing Status panel → expand the FAIL row to read the exact self-correlation.
- In the Alphas list detail modal, Check Submission may stay gray — use the full alpha detail page (`/alpha/<ID>`) instead.

## Tutorial mode

Reopens constantly. Reliable exit:
- RESULTS panel → bottom "Give feedback?" area → **Exit tutorial mode** link → confirm **Exit**.
- Or toggle top TUTORIAL tab grey, then close the yellow banner X.

### New tutorial checks (observed 2026-12-28)
- Platform reset interactive tutorial to Chapter 1 of 6 (0/7) and added a **Tutorial Checks** panel that lists explicit checks (e.g. `Use "returns" data field`, `Using redundant data field ...`).
- Checks are evaluated **when a simulation completes while its task is active**. If you advance to the next task using a simulation that finished under the previous task, append harmless whitespace (e.g. trailing space) to force a fresh run.
- A **"1 day streak"** celebration modal can pop up after simulation and cover the Next button; dismiss with `Cool!`.
- `Simulate` is disabled for an unchanged expression+settings; whitespace suffices to re-enable it.

## Browser extension instability

- Edge extension drops out every ~1–2 hours (`browsers_list` loses browser_id 2/3). Recovery: wait 30–60s or reopen Edge.
- Page can crash to "An Application Error Has Occurred" — reload restores it.
- Built-in WorkBuddy browser has no BRAIN login state — cannot substitute.
- Login expires ~3 days → sign-in page → **user must log in manually** (no credentials available).

## Editor input quirk

Ctrl+A inside the expression editor sometimes selects only part of the text, causing new expressions to **append** to the old one. Fix: click inside editor, press Ctrl+A **three times**, then Backspace, verify empty, then type.

## Submission tally

- After submitting, Challenge page may lag one cycle (T+1). Verify next day.
- Score updates ~14:00–15:00 Beijing time.
- Only alphas passing all 8 checks add points.

## The `underutilized` fields

Platform marks some fields `underutilized` and says simulations using only them "consume 0 of your daily quota". Tempting — but they are underutilized precisely because they have no stable predictive power. Tested 3 (fscore_bfl_growth, its backfill, multi_factor_acceleration_score_derivative): Sharpe -0.23 / -0.23 / -1.02. Zero quota ≠ free alpha.
