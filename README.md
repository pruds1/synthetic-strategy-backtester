# Synthetic strategy backtester

Runs a position rule over a price series. The rule sees only prices up to the previous close, so it cannot use the bar it is about to earn. A constant long position reproduces the buy-and-hold path. Turnover can be charged in basis points.

Hiring signal: a backtest harness that makes the look-ahead rule obvious and testable. Pair it with the synthetic prices in the portfolio platform when you want a demo path.

This is a focused companion to the [Investment Portfolio Management Platform](https://github.com/pruds1/Investment-Portfolio-Management-Platform). That project is the full ledger and desk. This repository isolates one skill so a reviewer can read the code and the tests in one sitting.

## Run the tests

```bash
python -m pip install -e ".[dev]"
pytest
```

Synthetic inputs only. Not investment, tax, or trading advice.
