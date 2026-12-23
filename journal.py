"""
Paper-trading journal + position-size calculator.

Study tool only. Demo/paper trades, no live orders, no signals,
no financial advice and absolutely no promised returns. The point is
risk discipline: decide what a trade can lose *before* entering it,
then journal whether the plan was followed.
"""
from dataclasses import dataclass


def position_size(account, risk_pct, entry, stop):
    """Units to trade so a stop-out loses ~risk_pct of the account."""
    if entry == stop:
        raise ValueError("entry and stop must differ")
    risk_amount = account * risk_pct / 100
    return risk_amount / abs(entry - stop)


def r_multiple(entry, stop, exit_price, side="long"):
    risk = abs(entry - stop)
    move = (exit_price - entry) if side == "long" else (entry - exit_price)
    return move / risk if risk else 0.0


@dataclass
class PaperTrade:
    symbol: str          # e.g. EURUSD, BTCUSDT (paper only)
    side: str
    entry: float
    stop: float
    exit_price: float = None
    note: str = ""

    @property
    def result_r(self):
        if self.exit_price is None:
            return None
        return round(r_multiple(self.entry, self.stop, self.exit_price, self.side), 2)


def summarise(trades):
    closed = [t for t in trades if t.result_r is not None]
    if not closed:
        return "no closed paper trades yet"
    wins = sum(1 for t in closed if t.result_r > 0)
    total_r = round(sum(t.result_r for t in closed), 2)
    return f"{len(closed)} closed, win rate {wins/len(closed):.0%}, total {total_r}R (paper)"


if __name__ == "__main__":
    print("units for 1% risk on 10000, entry 1.1000 stop 1.0950:",
          round(position_size(10000, 1, 1.1000, 1.0950)))
    trades = [PaperTrade("EURUSD", "long", 1.1000, 1.0950, 1.1100, "followed plan"),
              PaperTrade("BTCUSDT", "long", 60000, 58000, 58000, "stopped, as planned")]
    for t in trades:
        print(t.symbol, t.result_r, "R -", t.note)
    print(summarise(trades))
