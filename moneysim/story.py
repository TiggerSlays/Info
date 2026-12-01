"""Turn a finished simulation into a beat sheet of story moments for the script."""
from __future__ import annotations

import statistics

from .world import World


def _fmt(x: float) -> str:
    return f"-${-x:,.0f}" if x < 0 else f"${x:,.0f}"


def highlights(world: World) -> dict:
    days = world.daily
    final = days[-1]
    agents = world.agents
    nw0 = world.cfg.start_cash
    order = sorted(range(len(agents)), key=lambda i: -final["nw"][i])

    def path(i):
        series = [d["nw"][i] for d in days]
        peak = max(series)
        return {"id": i, "name": agents[i].name, "archetype": agents[i].archetype,
                "final": final["nw"][i], "peak": peak, "peak_day": series.index(peak) + 1,
                "low": min(series), "bankruptcies": agents[i].bankrupt_count,
                "thought": agents[i].thought}

    by_arch = {}
    for a in agents:
        by_arch.setdefault(a.archetype, []).append(final["nw"][a.id])
    arch = {k: {"count": len(v), "median": statistics.median(v), "best": max(v), "worst": min(v)}
            for k, v in by_arch.items()}

    # biggest single-day market move
    moves = [(days[i]["price"] / days[i - 1]["price"] - 1, days[i]["day"]) for i in range(1, len(days))]
    worst_day = min(moves)
    best_day = max(moves)

    # rise-and-fall stories: high peak, poor finish
    falls = sorted((path(i) for i in range(len(agents))), key=lambda p: -(p["peak"] - p["final"]))[:3]

    key_events = sorted((e for e in world.events if e["importance"] >= 3),
                        key=lambda e: e["day"])
    return {
        "setup": {"agents": len(agents), "days": world.day, "start_cash": nw0,
                  "archetype_counts": {k: v["count"] for k, v in arch.items()}},
        "winners": [path(i) for i in order[:3]],
        "losers": [path(i) for i in order[-3:]],
        "rise_and_fall": falls,
        "by_archetype": arch,
        "market": {"start": days[0]["price"], "end": final["price"],
                   "peak": max(d["price"] for d in days), "low": min(d["price"] for d in days),
                   "worst_day": {"day": worst_day[1], "change": worst_day[0]},
                   "best_day": {"day": best_day[1], "change": best_day[0]}},
        "town": {"businesses_opened": len(world.businesses),
                 "businesses_open_at_end": len(world.open_businesses()),
                 "bankruptcies": sum(1 for e in world.events if e["kind"] == "bankruptcy"),
                 "gini_end": round(world.gini(), 3),
                 "total_wealth_end": sum(final["nw"]),
                 "share_of_top_10pct": sum(final["nw"][i] for i in order[:len(agents) // 10])
                 / max(1.0, sum(max(0, x) for x in final["nw"]))},
        "key_events": key_events,
    }


def beat_sheet_markdown(h: dict) -> str:
    s, m, t = h["setup"], h["market"], h["town"]
    lines = [
        f"# Beat sheet: {s['agents']} AIs, {_fmt(s['start_cash'])} each, {s['days']} days", "",
        "## Setup",
        "Personalities: " + ", ".join(f"{v} {k}s" for k, v in sorted(s["archetype_counts"].items())), "",
        "## Ending",
    ]
    for rank, w in enumerate(h["winners"], 1):
        lines.append(f"- #{rank} richest: **{w['name']}** the {w['archetype']}: {_fmt(w['final'])} "
                     f"(peak {_fmt(w['peak'])} on day {w['peak_day']}). Last thought: \"{w['thought']}\"")
    for l in h["losers"]:
        lines.append(f"- Bottom: **{l['name']}** the {l['archetype']}: {_fmt(l['final'])}, "
                     f"bankrupt {l['bankruptcies']}x")
    lines += ["", "## Rise and fall"]
    for f in h["rise_and_fall"]:
        lines.append(f"- **{f['name']}** the {f['archetype']} peaked at {_fmt(f['peak'])} on day "
                     f"{f['peak_day']}, ended at {_fmt(f['final'])}")
    lines += ["", "## Personality scoreboard (median final net worth)"]
    for k, v in sorted(h["by_archetype"].items(), key=lambda kv: -kv[1]["median"]):
        lines.append(f"- {k}: median {_fmt(v['median'])}, best {_fmt(v['best'])}, "
                     f"worst {_fmt(v['worst'])} ({v['count']} agents)")
    lines += ["", "## Market",
              f"- TOWN index: {m['start']:.0f} → {m['end']:.0f} (peak {m['peak']:.0f}, low {m['low']:.0f})",
              f"- Worst day: day {m['worst_day']['day']} ({m['worst_day']['change']:+.1%}); "
              f"best day: day {m['best_day']['day']} ({m['best_day']['change']:+.1%})",
              "", "## Town",
              f"- Businesses opened: {t['businesses_opened']} (open at the end: {t['businesses_open_at_end']})",
              f"- Bankruptcies: {t['bankruptcies']}",
              f"- Top 10% hold {t['share_of_top_10pct']:.0%} of the wealth (Gini {t['gini_end']})",
              "", "## Key moments (timeline)"]
    for e in h["key_events"]:
        lines.append(f"- Day {e['day']}: {e['text']}")
    return "\n".join(lines) + "\n"
