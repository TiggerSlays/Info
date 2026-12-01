"""Core economy simulation: agents, businesses, a stock market and a bank.

Each call to World.step() advances one simulated day. Every notable thing that
happens is appended to World.events so the story finder and renderer can use it.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

FIRST_NAMES = (
    "Ava Ben Cleo Dax Eli Faye Gus Hana Ivo Jade Kai Lena Milo Nia Omar Pia Quin Rae Sami Tess "
    "Uma Vic Wren Xan Yara Zed Abe Bea Cal Dee Emi Finn Gia Hal Iris Jon Kit Lou Mae Ned "
    "Oli Pax Rex Sia Tom Una Val Wes Zoe Ari Bo Cy Dot Eve Flo Gil Hux Ida Jax Kip "
    "Lux Max Noa Ora Pip Roo Sol Tad Ula Vin Wil Yul Ziv Ada Bix Coy Dru Edo Fen Gwen "
    "Hux Ike Jem Kaz Lev Mox Nox Ozzy Pru Rhys Sky Tru Vex Wynn Yan Zane Arlo Brie Cass Dane"
).split()

# Archetypes give agents different default behaviour (used by the rule brain and
# described to the LLM brain).
ARCHETYPES = {
    "worker":       {"color": (86, 156, 214),  "desc": "steady job, spends most of income, rarely invests"},
    "saver":        {"color": (106, 190, 120), "desc": "frugal, saves cash, buys the index slowly"},
    "momentum":     {"color": (230, 160, 60),  "desc": "chases whatever the stock did lately"},
    "value":        {"color": (170, 120, 220), "desc": "buys when price is below fair value, sells when above"},
    "gambler":      {"color": (225, 80, 80),   "desc": "borrows to make big all-in bets"},
    "entrepreneur": {"color": (240, 210, 70),  "desc": "wants to own a business and hire people"},
}

BUSINESS_KINDS = ["Bakery", "Cafe", "Market", "Workshop", "Diner", "Tailor", "Books", "Garage"]

MAP_W, MAP_H = 56, 52          # town grid in tiles
FACTORY = (6, 6)
BANK = (28, 6)
EXCHANGE = (48, 6)


@dataclass
class Agent:
    id: int
    name: str
    archetype: str
    home: tuple[int, int]
    cash: float
    skill: float
    shares: float = 0.0
    debt: float = 0.0
    employer: int | None = None   # business id, or -1 for the factory
    bankrupt_count: int = 0
    thought: str = ""
    last_action: str = "idle"
    traded_today: bool = False
    biz_value: float = 0.0        # value of the business this agent owns (0 if none)
    boldness: float = 1.0         # personal quirk: scales how hard the agent acts
    patience: float = 1.0         # personal quirk: scales how long the agent waits

    def net_worth(self, price: float) -> float:
        return self.cash + self.shares * price + self.biz_value - self.debt


@dataclass
class Business:
    id: int
    owner: int
    kind: str
    pos: tuple[int, int]
    cash: float
    opened_day: int
    employees: list[int] = field(default_factory=list)
    open: bool = True
    quality: float = 1.0
    days_negative: int = 0
    revenue_today: float = 0.0


@dataclass
class Config:
    agents: int = 100
    days: int = 365
    start_cash: float = 1000.0
    seed: int = 7
    archetype_mix: dict | None = None
    factory_wage: float = 40.0        # base daily wage at the factory (outside money)
    daily_spend_frac: float = 0.6     # share of daily income spent at businesses
    min_daily_spend: float = 25.0
    business_cost: float = 4000.0
    loan_rate_daily: float = 0.0006   # ~24%/yr
    max_leverage: float = 3.0
    shock_prob: float = 0.012         # chance per day of a market news shock
    shares_outstanding: float = 20_000  # TOWN index share supply (market cap ~$2M at 100)
    price_impact: float = 5.0         # buying 1% of market cap moves price ~5%
    shop_wage: float = 34.0           # daily wage at a privately owned shop
    shop_rent: float = 90.0           # fixed daily cost of running a shop


class World:
    def __init__(self, cfg: Config):
        self.cfg = cfg
        self.rng = random.Random(cfg.seed)
        self.day = 0
        self.events: list[dict] = []
        self.price = 100.0
        self.price_history: list[float] = [self.price]
        self.fundamental = 100.0
        self.businesses: list[Business] = []
        self.daily: list[dict] = []   # per-day snapshot used by renderer/story
        self.ath_networth = 0.0
        self.richest_id: int | None = None
        self.milestones_hit: set[tuple[int, int]] = set()
        self._make_agents()
        self._lots = self._make_lots()

    # ---------- setup ----------
    def _make_agents(self):
        mix = self.cfg.archetype_mix or {
            "worker": 0.30, "saver": 0.15, "momentum": 0.18,
            "value": 0.12, "gambler": 0.10, "entrepreneur": 0.15,
        }
        kinds = list(mix)
        weights = [mix[k] for k in kinds]
        names = FIRST_NAMES[:]
        self.rng.shuffle(names)
        homes = [(x, y) for y in range(22, MAP_H - 2, 3) for x in range(3, MAP_W - 2, 3)]
        self.rng.shuffle(homes)
        self.agents = []
        for i in range(self.cfg.agents):
            arche = self.rng.choices(kinds, weights)[0]
            name = names[i % len(names)] + ("" if i < len(names) else str(i // len(names) + 1))
            a = Agent(i, name, arche, homes[i % len(homes)], self.cfg.start_cash,
                      skill=max(0.5, self.rng.gauss(1.0, 0.25)),
                      boldness=min(2.0, max(0.3, self.rng.gauss(1.0, 0.35))),
                      patience=min(2.0, max(0.3, self.rng.gauss(1.0, 0.35))))
            a.employer = -1 if self.rng.random() < 0.85 else None
            self.agents.append(a)

    def _make_lots(self):
        lots = [(x, y) for y in (12, 16) for x in range(4, MAP_W - 3, 4)]
        self.rng.shuffle(lots)
        return lots

    # ---------- helpers ----------
    def log(self, kind: str, text: str, agents=(), importance: int = 1, **extra):
        self.events.append({"day": self.day, "kind": kind, "text": text,
                            "agents": list(agents), "importance": importance, **extra})

    def business_by_id(self, bid):
        return self.businesses[bid]

    def open_businesses(self):
        return [b for b in self.businesses if b.open]

    def market_summary(self) -> dict:
        h = self.price_history
        def ret(n):
            return (h[-1] / h[-1 - n] - 1) if len(h) > n else 0.0
        return {"price": round(h[-1], 2), "fair_value": round(self.fundamental, 2),
                "change_7d": round(ret(7), 3), "change_30d": round(ret(30), 3)}

    # ---------- the day ----------
    def step(self, decisions: dict[int, dict]):
        """Advance one day. `decisions` maps agent id -> action dict from a brain."""
        self.day += 1
        cfg, rng = self.cfg, self.rng
        for a in self.agents:
            a.traded_today = False

        # 1. income
        income = {}
        for a in self.agents:
            wage = 0.0
            if a.employer == -1:
                wage = cfg.factory_wage * a.skill
            elif a.employer is not None:
                b = self.businesses[a.employer]
                wage = cfg.shop_wage * a.skill
                if a.employer is not None and b.owner == a.id:
                    wage = 0.0            # owners live off profits, not wages
                b.cash -= wage
            a.cash += wage
            income[a.id] = wage

        # 2. spending: households buy goods; money flows to open businesses
        opens = self.open_businesses()
        for b in opens:
            b.revenue_today = 0.0
        for a in self.agents:
            spend = max(cfg.min_daily_spend, income[a.id] * cfg.daily_spend_frac + a.cash * 0.002)
            if a.archetype == "saver":
                spend *= 0.7
            spend = min(spend, max(0.0, a.cash))
            a.cash -= spend
            if opens:
                weights = [b.quality / (1 + 0.15 * len(opens)) for b in opens]
                b = rng.choices(opens, weights)[0]
                b.cash += spend
                b.revenue_today += spend
            # with no businesses the money leaves town (imports)

        # 3. businesses: profit to owner, close if insolvent
        for b in opens:
            owner = self.agents[b.owner]
            b.cash -= cfg.shop_rent
            if b.cash > 600:
                payout = (b.cash - 600) * 0.5
                b.cash -= payout
                owner.cash += payout
            b.days_negative = b.days_negative + 1 if b.cash < 0 else 0
            b.quality = max(0.3, min(2.5, b.quality + rng.gauss(0, 0.03)))
            if b.days_negative >= 10:
                self._close_business(b, "ran out of cash")

        # 4. agent decisions (stock, loans, businesses, jobs)
        for a in self.agents:
            d = decisions.get(a.id) or {"action": "hold"}
            a.thought = d.get("thought", a.thought)
            self._apply(a, d)

        # 5. market price update
        self._update_market()

        # 6. business valuations, interest, bankruptcy
        for a in self.agents:
            a.biz_value = 0.0
        for b in self.open_businesses():
            self.agents[b.owner].biz_value = max(0.0, b.cash) + 8 * b.revenue_today
        for a in self.agents:
            if a.debt > 0:
                a.debt *= 1 + cfg.loan_rate_daily
            nw = a.net_worth(self.price)
            if a.debt > 0 and nw < -50:
                self._bankrupt(a)
            elif a.cash < 0:
                if a.shares > 0:
                    self._sell(a, min(a.shares, (-a.cash) / self.price + 0.01), forced=True)
                if a.cash < 0:
                    a.debt += -a.cash
                    a.cash = 0.0

        # 7. hiring: unemployed agents get jobs at businesses with cash, else factory
        for a in self.agents:
            if a.employer is None and rng.random() < 0.15:
                hiring = [b for b in self.open_businesses()
                          if b.cash > 300 and b.revenue_today > 45 * (len(b.employees) + 1)]
                if hiring:
                    b = rng.choice(hiring)
                    b.employees.append(a.id)
                    a.employer = b.id
                elif rng.random() < 0.5:
                    a.employer = -1

        self._check_milestones()
        self._snapshot()

    # ---------- actions ----------
    def _apply(self, a: Agent, d: dict):
        act = d.get("action", "hold")
        pct = max(0.0, min(1.0, float(d.get("amount_pct", 0.0) or 0.0)))
        a.last_action = act
        if act == "buy_stock":
            spend = a.cash * pct
            if spend > 5:
                self._buy(a, spend)
        elif act == "sell_stock":
            qty = a.shares * pct
            if qty > 0:
                self._sell(a, qty)
        elif act == "take_loan":
            nw = max(0.0, a.net_worth(self.price))
            room = nw * self.cfg.max_leverage - a.debt
            amt = room * pct
            if amt > 50:
                a.debt += amt
                a.cash += amt
                self.log("loan", f"{a.name} borrowed ${amt:,.0f} from the bank", [a.id],
                         importance=2 if amt > 2000 else 1, amount=amt)
        elif act == "repay_loan":
            pay = min(a.debt, a.cash * pct)
            a.debt -= pay
            a.cash -= pay
        elif act == "start_business":
            self._start_business(a)
        elif act == "quit_job" and a.employer is not None:
            self._leave_job(a)

    def _buy(self, a: Agent, dollars: float):
        dollars = min(dollars, a.cash)
        a.cash -= dollars
        a.shares += dollars / self.price
        self._order_flow += dollars
        a.traded_today = True

    def _sell(self, a: Agent, qty: float, forced: bool = False):
        qty = min(qty, a.shares)
        a.shares -= qty
        a.cash += qty * self.price
        self._order_flow -= qty * self.price
        a.traded_today = True

    def _start_business(self, a: Agent):
        if any(b.owner == a.id and b.open for b in self.businesses):
            return
        if a.cash < self.cfg.business_cost or not self._lots:
            return
        a.cash -= self.cfg.business_cost
        pos = self._lots.pop()
        kind = self.rng.choice(BUSINESS_KINDS)
        b = Business(len(self.businesses), a.id, kind, pos, cash=self.cfg.business_cost * 0.6,
                     opened_day=self.day, quality=max(0.5, self.rng.gauss(1.0, 0.35)))
        self.businesses.append(b)
        self._leave_job(a)
        a.employer = b.id
        b.employees.append(a.id)
        self.log("business_open", f"{a.name} opened {a.name}'s {kind}", [a.id],
                 importance=2, business=b.id)

    def _close_business(self, b: Business, why: str):
        b.open = False
        self._lots.append(b.pos)
        for eid in b.employees:
            self.agents[eid].employer = None
        owner = self.agents[b.owner]
        if b.cash < 0:
            owner.debt += -b.cash
        b.employees = []
        self.log("business_close", f"{owner.name}'s {b.kind} closed ({why})", [owner.id],
                 importance=2, business=b.id)

    def _leave_job(self, a: Agent):
        if a.employer is not None and a.employer >= 0:
            b = self.businesses[a.employer]
            if a.id in b.employees:
                b.employees.remove(a.id)
        a.employer = None

    def _bankrupt(self, a: Agent):
        if a.shares:
            self._sell(a, a.shares, forced=True)
        for b in self.businesses:
            if b.owner == a.id and b.open:
                self._close_business(b, "owner went bankrupt")
        lost = a.debt - a.cash
        a.cash, a.debt, a.shares = 0.0, 0.0, 0.0
        a.bankrupt_count += 1
        first = sum(1 for e in self.events if e["kind"] == "bankruptcy") == 0
        self.log("bankruptcy", f"{a.name} the {a.archetype} went bankrupt"
                 + (" — the first in town" if first else ""), [a.id],
                 importance=3 if first else 2, lost=lost)

    # ---------- market ----------
    _order_flow = 0.0

    def _update_market(self):
        rng = self.rng
        # fair value tracks total business profits plus a slow growth trend
        biz_value = sum(max(0.0, b.revenue_today) for b in self.open_businesses())
        target = 100 * (1 + 0.0004 * self.day) + biz_value * 0.004
        self.fundamental = 0.98 * self.fundamental + 0.02 * target
        market_cap = self.price * self.cfg.shares_outstanding
        impact = self.cfg.price_impact * self._order_flow / market_cap
        reversion = 0.02 * math.log(self.fundamental / self.price)
        shock = 0.0
        if rng.random() < self.cfg.shock_prob:
            shock = rng.choice([-1, 1]) * rng.uniform(0.06, 0.15)
            word = "crashed on bad news" if shock < 0 else "jumped on good news"
            self.log("shock", f"The TOWN index {word} ({shock:+.0%})", importance=2, change=shock)
        ret = impact + reversion + shock + rng.gauss(0, 0.012)
        ret = max(-0.35, min(0.35, ret))
        old = self.price
        self.price = max(1.0, self.price * math.exp(ret))
        self.price_history.append(self.price)
        self._order_flow = 0.0
        # crash / bubble detection
        h = self.price_history
        if len(h) > 30:
            peak = max(h[-30:])
            if self.price < peak * 0.75 and old >= peak * 0.75:
                self.log("crash", f"Market crash: TOWN fell {1 - self.price / peak:.0%} from its peak",
                         importance=3, change=self.price / peak - 1)
            low = min(h[-30:])
            if self.price > low * 1.5 and old <= low * 1.5:
                self.log("bubble", f"Bubble alert: TOWN is up {self.price / low - 1:.0%} in a month",
                         importance=3, change=self.price / low - 1)

    # ---------- bookkeeping ----------
    def _check_milestones(self):
        nws = [(a.net_worth(self.price), a) for a in self.agents]
        nws.sort(key=lambda t: -t[0])
        top_nw, top = nws[0]
        if top.id != self.richest_id and self.day > 3:
            prev = self.agents[self.richest_id].name if self.richest_id is not None else None
            self.log("new_richest", f"{top.name} the {top.archetype} is now the richest AI in town"
                     + (f", overtaking {prev}" if prev else "") + f" (${top_nw:,.0f})",
                     [top.id], importance=2, net_worth=top_nw)
        self.richest_id = top.id
        for nw, a in nws:
            for m in (10_000, 50_000, 100_000, 1_000_000):
                if nw >= m and (a.id, m) not in self.milestones_hit:
                    self.milestones_hit.add((a.id, m))
                    first = not any(k[1] == m for k in self.milestones_hit if k[0] != a.id)
                    self.log("milestone", f"{a.name} passed ${m:,}" + (" — first in town" if first else ""),
                             [a.id], importance=3 if first else 1, threshold=m)

    def _snapshot(self):
        self.daily.append({
            "day": self.day,
            "price": self.price,
            "fair": self.fundamental,
            "nw": [round(a.net_worth(self.price), 2) for a in self.agents],
            "cash": [round(a.cash, 2) for a in self.agents],
            "employer": [a.employer for a in self.agents],
            "traded": [a.traded_today for a in self.agents],
            "action": [a.last_action for a in self.agents],
            "thought": [a.thought for a in self.agents],
            "biz": [(b.id, b.pos, b.kind, b.owner, b.open) for b in self.businesses],
        })

    def gini(self) -> float:
        v = sorted(max(0.0, a.net_worth(self.price)) for a in self.agents)
        n, s = len(v), sum(v)
        if s == 0:
            return 0.0
        return sum((2 * (i + 1) - n - 1) * x for i, x in enumerate(v)) / (n * s)
