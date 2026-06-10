# Tax Lot Tracker

Tracks share lots and computes realized capital gains when selling, with selectable cost-basis methods (FIFO, LIFO, HIFO), automatic short- vs long-term classification based on a 365-day holding period, and per-method gain summaries. Tests confirm HIFO minimizes realized gains versus FIFO.

## Run

```bash
python3 -m src.main   # demo
python3 -m pytest -q  # tests
```

## Status

Scaffold with a working core implementation and smoke tests. Stdlib-only so it runs anywhere; extend as desired.
