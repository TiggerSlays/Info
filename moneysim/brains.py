"""Decision makers for agents.

RuleBrain   - fast, free, deterministic personalities (used by default).
ClaudeBrain - asks Claude once per decision round for every agent's move, in a
              single batched request with a strict JSON schema. Falls back to the
              rule brain for that round if the call fails or is refused.
"""
from __future__ import annotations

import json
import math
import random

from .world import ARCHETYPES, World

THOUGHTS = {
    "buy_stock": ["Prices only go up, right?", "Buying the dip.", "Time to put money to work.",
                  "Everyone's buying. I'm in.", "This is cheap. Loading up."],
    "sell_stock": ["Taking profits.", "Getting out before it drops.", "Too risky now.",
                   "I need the cash.", "This feels like a bubble."],
    "take_loan": ["Go big or go home.", "Borrowed money, bigger bets.", "Leverage is a superpower."],
    "repay_loan": ["Paying off the bank.", "Debt makes me nervous."],
    "start_business": ["My own shop. Finally.", "I'm done working for others."],
    "hold": ["Just working and saving.", "Waiting for the right moment.", "Not today."],
    "quit_job": ["I quit."],
}


class RuleBrain:
    def __init__(self, seed: int = 0):
        self.rng = random.Random(seed + 991)

    def decide(self, world: World) -> dict[int, dict]:
        rng = self.rng
        m = world.market_summary()
        p, fair = m["price"], m["fair_value"]
        mom7 = m["change_7d"]
        out = {}
        for a in world.agents:
            act, pct = "hold", 0.0
            k = a.archetype
            bold, wait = a.boldness, a.patience
            if k == "worker":
                if rng.random() < 0.03 and a.cash > 800:
                    act, pct = "buy_stock", 0.2
            elif k == "saver":
                if a.debt > 0 and a.cash > 200:
                    act, pct = "repay_loan", 0.8
                elif rng.random() < 0.10 and a.cash > 400:
                    act, pct = "buy_stock", 0.25
            elif k == "momentum":
                if mom7 > 0.04 * wait and a.cash > 50 and rng.random() < 0.7:
                    act, pct = "buy_stock", min(1.0, 0.5 * bold)
                elif mom7 < -0.04 * wait and a.shares > 0 and rng.random() < 0.7:
                    act, pct = "sell_stock", min(1.0, 0.7 * bold)
            elif k == "value":
                gap = math.log(fair / p)
                if gap > 0.08 * wait and a.cash > 50:
                    act, pct = "buy_stock", min(1.0, gap * 3 * bold)
                elif gap < -0.10 * wait and a.shares > 0:
                    act, pct = "sell_stock", min(1.0, -gap * 3 * bold)
            elif k == "gambler":
                r = rng.random()
                if a.debt == 0 and r < 0.06 * bold:
                    act, pct = "take_loan", min(1.0, rng.uniform(0.3, 0.8) * bold)
                elif a.cash > 100 and r < 0.4:
                    act, pct = "buy_stock", 1.0
                elif a.shares > 0 and mom7 < -0.08 * wait and r < 0.5:
                    act, pct = "sell_stock", 1.0
            elif k == "entrepreneur":
                owns = any(b.owner == a.id and b.open for b in world.businesses)
                if not owns and a.cash >= world.cfg.business_cost:
                    act = "start_business"
                elif not owns and a.cash > 1500 and a.debt == 0 and rng.random() < 0.02:
                    act, pct = "take_loan", 0.8
                elif owns and a.debt > 0 and a.cash > 500:
                    act, pct = "repay_loan", 0.5
            out[a.id] = {"action": act, "amount_pct": pct,
                         "thought": rng.choice(THOUGHTS[act]) if act != "hold" or rng.random() < 0.02 else a.thought}
        return out


DECISION_SCHEMA = {
    "type": "object",
    "properties": {
        "decisions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer"},
                    "action": {"type": "string", "enum": ["hold", "buy_stock", "sell_stock", "take_loan",
                                                           "repay_loan", "start_business", "quit_job"]},
                    "amount_pct": {"type": "number"},
                    "thought": {"type": "string"},
                },
                "required": ["id", "action", "amount_pct", "thought"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["decisions"],
    "additionalProperties": False,
}

SYSTEM_PROMPT = """You are the minds of every resident in a small simulated town economy.
Each resident is an independent AI with its own personality, money and goals. Each round you
decide one action per resident, staying true to that resident's personality and situation.

Actions:
- hold: do nothing new this round
- buy_stock: spend amount_pct (0-1) of cash on the TOWN index
- sell_stock: sell amount_pct (0-1) of shares
- take_loan: borrow amount_pct (0-1) of the remaining borrowing room (up to 3x net worth, ~24%/yr interest)
- repay_loan: use amount_pct (0-1) of cash to repay debt
- start_business: open a shop (costs the business cost in cash; you then employ yourself)
- quit_job: leave the current job

Residents can go bankrupt if borrowed bets go wrong, so reckless personalities should sometimes
be reckless and careful ones careful. Give every resident a short first-person thought
(at most 12 words) explaining the choice, written so it could be read aloud in a video."""


class ClaudeBrain:
    """Batched decisions from Claude. One API request per decision round."""

    def __init__(self, model: str = "claude-opus-5-5", every_days: int = 7, seed: int = 0,
                 effort: str = "low"):
        import anthropic  # imported lazily so the rule brain works without the SDK

        self.anthropic = anthropic
        self.client = anthropic.Anthropic()
        self.model = model
        self.every = every_days
        self.effort = effort
        self.fallback = RuleBrain(seed)
        self.last: dict[int, dict] = {}
        self.calls = 0
        self.failures = 0
        self.usage = {"input_tokens": 0, "output_tokens": 0}

    def decide(self, world: World) -> dict[int, dict]:
        # Between Claude rounds, agents keep working and hold their positions.
        if world.day % self.every != 0 and self.last:
            return {i: {"action": "hold", "amount_pct": 0, "thought": d.get("thought", "")}
                    for i, d in self.last.items()}
        try:
            decisions = self._ask(world)
        except TypeError as e:
            if "authentication" in str(e):
                raise SystemExit("No Anthropic API credentials found. Set ANTHROPIC_API_KEY "
                                 "(or run `ant auth login`), or use --brain rules.") from None
            raise
        except self.anthropic.AuthenticationError:
            raise SystemExit("The Anthropic API key was rejected. Check ANTHROPIC_API_KEY.") from None
        except (self.anthropic.APIError, ValueError, KeyError, StopIteration) as e:
            self.failures += 1
            print(f"[claude-brain] day {world.day}: falling back to rules ({type(e).__name__}: {e})")
            decisions = self.fallback.decide(world)
        self.last = decisions
        return decisions

    def _ask(self, world: World) -> dict[int, dict]:
        price = world.price
        rows = []
        for a in world.agents:
            owns = any(b.owner == a.id and b.open for b in world.businesses)
            job = ("own business" if owns else "factory" if a.employer == -1
                   else "unemployed" if a.employer is None else "shop job")
            rows.append(f"{a.id}|{a.name}|{a.archetype}|cash {a.cash:.0f}|shares {a.shares:.1f}"
                        f"|debt {a.debt:.0f}|net {a.net_worth(price):.0f}|{job}")
        m = world.market_summary()
        user = (
            f"Day {world.day}. TOWN index {m['price']} (fair value about {m['fair_value']}, "
            f"7-day {m['change_7d']:+.1%}, 30-day {m['change_30d']:+.1%}). "
            f"Business cost ${world.cfg.business_cost:,.0f}. Open businesses: {len(world.open_businesses())}.\n\n"
            "Personalities: " + "; ".join(f"{k} = {v['desc']}" for k, v in ARCHETYPES.items()) + "\n\n"
            "Residents (id|name|personality|cash|shares|debt|net worth|job):\n" + "\n".join(rows) +
            "\n\nReturn one decision for every resident id."
        )
        resp = self.client.beta.messages.create(
            model=self.model,
            max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user}],
            output_config={"effort": self.effort,
                           "format": {"type": "json_schema", "schema": DECISION_SCHEMA}},
        )
        self.calls += 1
        self.usage["input_tokens"] += resp.usage.input_tokens
        self.usage["output_tokens"] += resp.usage.output_tokens
        if resp.stop_reason == "refusal":
            raise ValueError("request refused")
        if resp.stop_reason == "max_tokens":
            raise ValueError("response truncated")
        text = next(b.text for b in resp.content if b.type == "text")
        data = json.loads(text)
        out = {int(d["id"]): d for d in data["decisions"]}
        if len(out) < len(world.agents) * 0.8:
            raise ValueError(f"only {len(out)} decisions returned")
        return out
