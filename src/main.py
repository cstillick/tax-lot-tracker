from .lots import LotTracker
def main():
    for method in ("FIFO", "LIFO", "HIFO"):
        t = LotTracker(method)
        t.buy(100, 10.0, date=0)
        t.buy(100, 20.0, date=100)
        t.buy(100, 15.0, date=200)
        t.sell(150, 25.0, date=500)
        tot = t.realized_total()
        print(f"{method}: total realized gain = ${tot['total']:.2f}  "
              f"(short ${tot['short_term']:.2f}, long ${tot['long_term']:.2f}), "
              f"{t.remaining_shares():.0f} shares left")
if __name__ == "__main__":
    main()
