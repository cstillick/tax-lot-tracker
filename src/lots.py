"""Capital-gains tax lot tracker. Records buys as lots and matches sells against
them using FIFO, LIFO, or HIFO, computing realized gains and holding period."""
from collections import deque

class InsufficientShares(Exception):
    pass

class LotTracker:
    def __init__(self, method="FIFO"):
        assert method in ("FIFO", "LIFO", "HIFO")
        self.method = method
        self.lots = []   # each: {"qty", "price", "date"}
        self.realized = []

    def buy(self, qty, price, date):
        self.lots.append({"qty": qty, "price": price, "date": date})

    def _pick_order(self):
        if self.method == "FIFO":
            return list(range(len(self.lots)))
        if self.method == "LIFO":
            return list(range(len(self.lots)-1, -1, -1))
        # HIFO: highest cost basis first (minimizes gains)
        return sorted(range(len(self.lots)), key=lambda i: -self.lots[i]["price"])

    def sell(self, qty, price, date):
        total = sum(l["qty"] for l in self.lots)
        if qty > total + 1e-9:
            raise InsufficientShares(f"selling {qty}, only {total} held")
        remaining = qty; gains = []
        for i in self._pick_order():
            if remaining <= 1e-12: break
            lot = self.lots[i]
            if lot["qty"] <= 0: continue
            take = min(lot["qty"], remaining)
            gain = (price - lot["price"]) * take
            term = "long" if (date - lot["date"]) >= 365 else "short"
            g = {"qty": take, "proceeds": price*take, "basis": lot["price"]*take,
                 "gain": gain, "term": term, "acquired": lot["date"], "sold": date}
            gains.append(g); self.realized.append(g)
            lot["qty"] -= take; remaining -= take
        self.lots = [l for l in self.lots if l["qty"] > 1e-12]
        return gains

    def realized_total(self):
        short = sum(g["gain"] for g in self.realized if g["term"] == "short")
        long_ = sum(g["gain"] for g in self.realized if g["term"] == "long")
        return {"short_term": short, "long_term": long_, "total": short + long_}

    def remaining_shares(self):
        return sum(l["qty"] for l in self.lots)
