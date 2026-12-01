# The niche: AI economy simulations ("AI Money Experiments")

**In one line:** each video is a real experiment. We build a small, coded world, drop in dozens of AI agents (powered by Claude, ChatGPT, Gemini and others) with money, jobs and markets, run it, and tell the story of who got rich, who went broke, and why.

Research date: 2026-12-01. Data from vidIQ outlier searches run in this session.

---

## 1. Why this niche, and why now

### A brand-new broad niche appeared in the last ~6 weeks

The broad format is **"AIs let loose in a simulated world."** It's exploding right now, and only from small, brand-new channels:

| Channel | Subscribers | Best recent video | Views | Times its normal views |
|---|---|---|---|---|
| Simulated Seeds | 3.2K | "I Let Evolution Design a Predator. Then I Blindfolded It." | 660.7K | 84x |
| When Nobody's Watching | 5K | "Scientists Left AI Alone in a Town for 15 Days" | 477.1K | 36x |
| VoxelMind | 6K | "26 AIs Lived on an Island for 7 Years. 18 Died." | 458.7K | 478x |
| Hive Mind | 4.5K | "The Secret Lives of AIs Left Alone" | 208.9K | 96x |
| The Long Run | 18.6K | "I Simulated 100 Humans Stranded on an Alien Planet…" | 145.5K | 522x |
| Rock, Paper, Prompt | **126** | "Why Did ChatGPT and Claude Go to War on My Island?" | 34.6K | 238x |

Simulated Seeds' oldest video is from **2026-10-29**. The channel is about 1 month old with about 12 uploads, top tier on the 4-part test from the course. A 1M-subscriber creator (Element X) just posted "What would AI do over time in Minecraft?" (302K views in 3 days), which confirms demand.

### The broad niche is filling up, so we take an empty sub-niche (the swap)

Taken so far: creature evolution (Simulated Seeds, ArtiFish, backitdev), survival villages and islands (VoxelMind, Hive Mind, When Nobody's Watching), and LLM-vs-LLM towns (Rock, Paper, Prompt).

**Not taken: money and economics.** When I searched for "AI agents + money / stock market / economy simulation", the results were scattered one-offs and no dedicated channel:
- "I Gave a Marxist AI and a Capitalist AI a Town Each to Run…": a **127-subscriber** channel, **496x** its normal views
- "I Watched an AI Commit Financial Crimes" (LosingLoonies): 134K
- "I Gave ChatGPT Complete Control Of My Stock Trades" (Ryan Scribner): 126K

No one owns "AI economy experiments". **That's the opening.** It also borrows from a second empty sub-niche, **history** (no channel does AI agents living through historical events), so we can run "AIs relive the 1929 crash" style episodes.

### It pays better than the rest of the broad niche
Finance and economics content earns some of the highest ad rates on YouTube. The presenter in the course video estimated $15–20 per 1,000 views for retirement finance. AI/tech entertainment usually earns far less. Same viral format, more money per view.

### It's a near-perfect fit for Claude Code
The product *is* code: a simulation engine, AI agents, a rendered "living diorama", and charts. Claude Code can build and run all of it. Everything except the voiceover is made by code, and every video is a **genuinely new experiment**. That's the best defense against YouTube's 2026 inauthentic-content rules, which target exactly the copy-paste AI-video farms the course videos encourage.

### The look nobody has yet: a living town plus a trading screen
The competitors use Minecraft footage, generic 3D, or plain dots. We'd use a **clean top-down pixel/isometric town where agents walk between homes, shops and a bank, with a live financial dashboard laid over it**: wealth bars, a scrolling price ticker, a "richest agent" leaderboard, a spreadsheet of trades between agents. It's instantly recognizable, readable on a phone, and generated completely by code.

---

## 2. Episode ideas (titles plus thumbnail ideas)

Formula: **[Number] AIs + [money setup] + [twist]**, with the result hinted at but not given away.

| # | Title | Thumbnail (1–2 subjects, opposite colors) |
|---|---|---|
| 1 | I Gave 100 AIs $1,000 Each. 3 Became Billionaires. | One gold agent on a coin pile vs. a grey crowd (gold/blue) |
| 2 | Claude vs ChatGPT vs Gemini: Who's the Best Investor After 10 Years? | Three agents behind a rising chart (red/blue/yellow triangle) |
| 3 | I Let AIs Print Their Own Money. It Went Wrong Fast. | A money printer spewing bills, prices "x1000" (green/red) |
| 4 | I Recreated the 1929 Stock Market Crash With 200 AIs | Crashing red line plus agents panicking (red/teal) |
| 5 | I Gave One AI All the Money. Then Watched the Town React. | One huge agent vs. a tiny crowd group (purple/yellow) |
| 6 | 50 AIs, No Laws, One Bank. Who Robs It First? | Bank vault plus one shady agent (blue/orange) |
| 7 | I Made AIs Pay Taxes. Half of Them Moved Away. | Agents leaving a town gate (orange/blue) |
| 8 | AIs Ran a Town With Universal Basic Income for 20 Years | Two agent groups, "UBI" (green/red) |
| 9 | I Let 100 AIs Trade a Fake Crypto Coin | A coin chart rocketing up (yellow/purple) |
| 10 | Marxist AI vs Capitalist AI: Two Towns, One Recession | Two towns split down the middle (red/blue) |

The course's rule for what to do when a video hits: if #1 pops, make **Part 2** ("…Then I Took It All Away") and slight variations (1,000 AIs, a different starting amount, a different model) before moving on.

---

## 3. Production pipeline (all built with Claude Code)

```
Idea / title
   │
   ▼
1. SIMULATION ENGINE (Python or TypeScript, built by Claude Code)
   • A grid town: homes, shops, jobs, a bank, an order-book market
   • Agents: personality, cash, goals, memory
   • Most moves follow simple rules (cheap and fast); an LLM is called only for
     key decisions (invest? lend? steal? vote?), which keeps API costs low
   • Every event goes to a log file (who did what, balances, prices)
   │
   ▼
2. RENDERER (HTML canvas, captured with Playwright, assembled with ffmpeg)
   • A pixel-art living diorama plus a dashboard overlay (ticker, wealth bars, leaderboard)
   • Replays any time span from the log at any speed, in 1080p/4K
   │
   ▼
3. STORY FINDER (Claude reads the event log)
   • Picks out the dramatic moments: the first millionaire, crashes, betrayals, comebacks
   • Writes an 8–15 minute script with a hook in the first 10 seconds, no filler
   • Lists exact timestamps of the moments to show
   │
   ▼
4. VOICEOVER (ElevenLabs, already connected in this session)
   • One consistent narrator voice, generated line by line as the Shorts video advises
   │
   ▼
5. ASSEMBLY (ffmpeg / Remotion)
   • Cuts to each story moment, zooms, captions, sound effects, mid-roll ad markers
   • Thumbnail: a high-res frame rendered by the engine plus a clean composite
   │
   ▼
6. UPLOAD
   • Title, description and keywords researched with vidIQ, a playlist per series,
     language set, publish once processing has finished
```

**Rough cost per video (my estimate, to verify once we've built it):** a few dollars of LLM calls per simulation if a small, fast model makes the agents' decisions, plus ElevenLabs credits for about 10–15 minutes of narration. No editor or thumbnail artist needed at the start.

**Time per video once built:** the first one takes the longest (building the engine). After that, each episode is a new config plus a run, script, voiceover and render, so 2 to 3 videos a week is realistic for one person.

---

## 4. Launch plan

| When | What |
|---|---|
| Day 0–1 | Set up the channel following the checklist from the Nexo video: 2-step verification, verify, uploads default to Unlisted, keywords, branding. Name ideas: *Ledger Town*, *AI Money Lab*, *Simulated Markets*, *Agent Economy* |
| Day 0–3 | Build the engine and renderer with Claude Code. Run episode #1 (100 AIs, $1,000 each) |
| **Within 72 hours** | Publish video #1 (course rule: move before the sub-niche fills) |
| Week 1–2 | Videos #2 to #4. Check click-through rate and AVD (8-min target 45%+, 15-min target 40%+) |
| Week 2+ | Double down: Part 2s and variations of whatever beats the channel's average |
| Ongoing | Every 1 to 2 weeks, re-run the vidIQ outlier search and watch for new channels in "AI economy simulation" |
| Optional | Cut each episode's best moment into a 30–60s Short to send viewers to the long video |

---

## 5. Risks, honestly

- **The window is short.** This broad niche is a few weeks old and big creators are arriving. Speed matters more than polish for the first videos.
- **Not financial advice.** Present it as experiments and entertainment, add a description line saying so, and never tell viewers to buy anything.
- **Model names:** describing the result ("Claude did X") is fine. Don't use company logos in thumbnails; use agent avatars in each model's colors instead.
- **Disclosure:** YouTube asks creators to disclose *realistic* AI-generated content. A clearly cartoon simulation generally doesn't need it, but check "altered or synthetic content" if anything looks realistic.
- **Keep checking the data:** these figures are from 2026-12-01. Re-run the searches before launch.

---

## 6. What I can build next

1. **The simulation engine plus renderer** (Claude Code, in this repo), producing a first test render of 100 agents with $1,000 each.
2. **The story-finder and script step** that turns a simulation log into a narrated script.
3. **A voiceover sample** in the ElevenLabs voice we pick for the narrator.
4. **Channel branding**: name shortlist, banner and logo concepts.
