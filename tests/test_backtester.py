import pytest

from backtester import run_backtest


def test_always_long_matches_buy_and_hold_and_sees_no_future_price():
    prices = [10, 11, 12, 9, 13]
    result = run_backtest(prices, lambda history: 1.0)
    assert result["terminal"] == pytest.approx(13 / 10)
    assert result["history_lengths"] == [1, 2, 3, 4]


def test_flat_position_and_trading_cost():
    prices = [10, 12, 8, 11]
    flat = run_backtest(prices, lambda history: 0.0, initial=5)
    assert flat["terminal"] == pytest.approx(5)

    def flip(history: list[float]) -> float:
        return 1.0 if len(history) % 2 else 0.0

    free = run_backtest(prices, flip, cost_bps=0)
    costly = run_backtest(prices, flip, cost_bps=50)
    assert costly["terminal"] < free["terminal"]
