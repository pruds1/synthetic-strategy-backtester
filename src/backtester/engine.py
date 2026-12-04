"""A small backtest loop with no look-ahead."""

from __future__ import annotations


def run_backtest(prices: list[float], position_fn, initial: float = 1.0, cost_bps: float = 0.0) -> dict:
    if len(prices) < 2:
        raise ValueError("Need at least two prices")
    if any(price <= 0 for price in prices):
        raise ValueError("Prices must be positive")
    if initial <= 0:
        raise ValueError("Initial equity must be positive")
    equity = [initial]
    history_lengths: list[int] = []
    position = 0.0
    for index in range(1, len(prices)):
        history = prices[:index]
        history_lengths.append(len(history))
        new_position = float(position_fn(history))
        if not 0.0 <= new_position <= 1.0:
            raise ValueError("Position must be between 0 and 1")
        turnover_cost = abs(new_position - position) * (cost_bps / 10_000.0)
        bar_return = prices[index] / prices[index - 1] - 1.0
        equity.append(equity[-1] * (1.0 + new_position * bar_return) * (1.0 - turnover_cost))
        position = new_position
    return {"equity": equity, "terminal": equity[-1], "history_lengths": history_lengths}
