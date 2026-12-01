# moneysim: the AI Money Experiments engine

Simulates a town of AI agents with money, jobs, shops, a stock index and a bank, then renders it as a 1080p video: a living pixel town plus a live financial dashboard. It also writes a beat sheet of the best story moments for the script.

![Day 234 of a test run: market crash](samples/day234_crash.png)

## Quick start

```bash
pip install pillow anthropic     # ffmpeg must also be installed
python -m moneysim.run --out runs/ep01 --title "100 AIs · \$1,000 each"
```

The output folder gets:

| File | What it is |
|---|---|
| `simulation.mp4` | 1920×1080 video, 30fps (365 days ≈ 73 s at the default 6 frames/day) |
| `beat_sheet.md` | Winners, losers, rise-and-fall arcs, a scoreboard by personality, market extremes, a timeline of key moments |
| `highlights.json` | The same data in machine-readable form (for scripting) |
| `events.jsonl` | Every logged event (loans, shop openings and closings, bankruptcies, crashes, milestones) |
| `world.pkl` | The full finished world, for re-rendering without re-simulating |
| `dayNNN.png` | Optional stills (`--still 120`), useful for thumbnails |

A full year simulates in under a second and renders in about 30–40 seconds.

## Useful options

```
--agents 100 --days 365 --start-cash 1000 --seed 7
--brain rules|claude            # who makes the decisions (see below)
--model claude-opus-5-5         # model for --brain claude
--decide-every 7                # days between Claude decision rounds
--frames-per-day 6 --fps 30     # slower or faster video
--no-video --still 60 --still 300
```

Change `--seed` to get a different town and a different story from the same setup.

## The two brains

- **`rules` (default, free):** six personality types, each agent with its own boldness and patience quirks: worker, saver, momentum trader, value investor, gambler (borrows to make all-in bets), entrepreneur (opens shops). Great for testing and fast iteration.
- **`claude`:** once per decision round, one batched request asks Claude for every agent's move, with a strict JSON schema. Each agent also gets a short first-person "thought" that shows up as speech bubbles in the video and gives the narration real lines to quote.
  - It uses server-side refusal fallbacks (`fallbacks: "default"`) and drops to the rule brain for any round that fails, so a long run never dies halfway.
  - It needs Anthropic API credentials (`ANTHROPIC_API_KEY`, or `ant auth login`).
  - Cost scales with agents × decision rounds. Each round sends a ~100-line table and gets ~100 short decisions back. The default effort is `low`, since the decisions are simple.
  - `--model` lets you pick a different model if you want a cheaper or faster run.

## How the economy works (one simulated day)

1. **Income:** factory wages (money flowing into town) or shop wages.
2. **Spending:** households spend at the open shops (weighted by each shop's quality). With no shops, the money leaves town.
3. **Shops:** pay rent and wages, pass profit to their owner, and close after 10 days in the red.
4. **Decisions:** buy or sell the TOWN index, take or repay loans, open a shop, quit a job.
5. **Market:** price impact from net buying (relative to market cap), a pull toward fair value, random news shocks; crashes and bubbles are detected and logged.
6. **Bank:** daily interest; anyone with debt whose net worth drops below zero goes bankrupt (shares sold, shop closed, debt wiped).
7. **Hiring:** unemployed agents get jobs at shops that can afford them, or at the factory.

Net worth counts cash, shares and the value of a business, minus debt. Tuning knobs live in `Config` in `world.py`.

## Files

- `world.py`: the simulation (agents, shops, market, bank, events, daily snapshots)
- `brains.py`: `RuleBrain` and `ClaudeBrain`
- `story.py`: highlight extraction and the beat sheet
- `render.py`: Pillow frames piped into ffmpeg (video and stills)
- `run.py`: command-line entry point
