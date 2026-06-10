import pytest
from src.lots import LotTracker, InsufficientShares

def test_fifo_basis():
    t = LotTracker("FIFO")
    t.buy(100, 10.0, 0); t.buy(100, 20.0, 100)
    g = t.sell(100, 30.0, 500)
    assert abs(t.realized_total()["total"] - (30-10)*100) < 1e-6

def test_hifo_minimizes_gain():
    fifo = LotTracker("FIFO"); hifo = LotTracker("HIFO")
    for t in (fifo, hifo):
        t.buy(100, 10.0, 0); t.buy(100, 20.0, 100)
        t.sell(100, 25.0, 500)
    assert hifo.realized_total()["total"] < fifo.realized_total()["total"]

def test_holding_period():
    t = LotTracker("FIFO")
    t.buy(10, 5.0, 0)
    g = t.sell(10, 9.0, 400)  # > 365 days
    assert g[0]["term"] == "long"

def test_oversell_raises():
    t = LotTracker("FIFO"); t.buy(10, 1.0, 0)
    with pytest.raises(InsufficientShares):
        t.sell(20, 2.0, 1)
