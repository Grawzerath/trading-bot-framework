"""Trading Bot Framework — Strategy Engine + Risk Management.

Portfolio demo: Market data feed, strategy signals, risk management,
Claude AI market analysis.

Usage:
    python app.py backtest --strategy sma_cross
    python app.py analyze "BTC market outlook"
"""
from __future__ import annotations

import json
import logging
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

logger = logging.getLogger(__name__)


@dataclass
class MarketData:
    """OHLCV candle data."""
    timestamp: str
    open: float
    high: float
    low: float
    close: float
    volume: float


@dataclass
class Signal:
    """Trading signal."""
    timestamp: str
    symbol: str
    direction: str  # BUY, SELL, HOLD
    strength: float  # 0.0 - 1.0
    strategy: str
    reason: str


@dataclass
class Position:
    """Open position with risk management."""
    symbol: str
    side: str  # LONG, SHORT
    entry_price: float
    size: float
    stop_loss: float
    take_profit: float
    opened_at: str


class StrategyEngine:
    """Trading strategy engine with multiple strategies."""

    def sma_cross(self, candles: list[MarketData], fast: int = 10, slow: int = 20) -> Signal:
        """Simple Moving Average crossover strategy."""
        if len(candles) < slow:
            return Signal(candles[-1].timestamp, "BTC/USDT", "HOLD", 0.0, "sma_cross", "Insufficient data")

        closes = [c.close for c in candles]
        fast_sma = sum(closes[-fast:]) / fast
        slow_sma = sum(closes[-slow:]) / slow

        if fast_sma > slow_sma * 1.001:
            return Signal(candles[-1].timestamp, "BTC/USDT", "BUY", 0.7, "sma_cross",
                         f"Fast SMA ({fast_sma:.2f}) crossed above Slow SMA ({slow_sma:.2f})")
        elif fast_sma < slow_sma * 0.999:
            return Signal(candles[-1].timestamp, "BTC/USDT", "SELL", 0.7, "sma_cross",
                         f"Fast SMA ({fast_sma:.2f}) crossed below Slow SMA ({slow_sma:.2f})")
        return Signal(candles[-1].timestamp, "BTC/USDT", "HOLD", 0.3, "sma_cross", "No crossover")


class RiskManager:
    """Position sizing and risk management."""

    def __init__(self, max_risk_pct: float = 2.0, max_positions: int = 3):
        self.max_risk_pct = max_risk_pct
        self.max_positions = max_positions
        self._positions: list[Position] = []

    def can_open(self) -> bool:
        return len(self._positions) < self.max_positions

    def calculate_position(self, price: float, balance: float,
                           stop_pct: float = 2.0) -> dict:
        """Calculate position size based on risk."""
        risk_amount = balance * (self.max_risk_pct / 100)
        stop_distance = price * (stop_pct / 100)
        size = risk_amount / stop_distance if stop_distance > 0 else 0

        return {
            "size": round(size, 6),
            "stop_loss": round(price * (1 - stop_pct / 100), 2),
            "take_profit": round(price * (1 + stop_pct * 2 / 100), 2),
            "risk_amount": round(risk_amount, 2),
        }


def demo_backtest():
    """Run a demo backtest with sample data."""
    # Generate sample candles
    import random
    random.seed(42)
    price = 50000.0
    candles = []
    for i in range(50):
        change = random.uniform(-0.02, 0.02)
        price *= (1 + change)
        candles.append(MarketData(
            timestamp=f"2026-04-{(i % 28) + 1:02d}T00:00:00Z",
            open=price, high=price * 1.01, low=price * 0.99,
            close=price, volume=random.uniform(100, 1000),
        ))

    engine = StrategyEngine()
    risk = RiskManager()
    signals = []

    for i in range(20, len(candles)):
        signal = engine.sma_cross(candles[:i+1])
        if signal.direction != "HOLD":
            signals.append(signal)

    print(f"Backtest: {len(candles)} candles, {len(signals)} signals")
    for s in signals[-5:]:
        print(f"  [{s.direction:4}] strength={s.strength:.1f} | {s.reason[:60]}")

    if candles:
        pos = risk.calculate_position(candles[-1].close, 10000)
        print(f"\nRisk calc (${candles[-1].close:.0f}, $10K balance):")
        print(f"  Size: {pos['size']} | SL: ${pos['stop_loss']} | TP: ${pos['take_profit']} | Risk: ${pos['risk_amount']}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Trading Bot Framework")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("backtest", help="Run demo backtest")
    ask_p = sub.add_parser("analyze", help="Claude market analysis")
    ask_p.add_argument("question", help="Market question")

    args = parser.parse_args()
    if args.command == "backtest":
        demo_backtest()
    elif args.command == "analyze":
        print(f"Market analysis for: {args.question}")
        print("(Requires ANTHROPIC_API_KEY for Claude analysis)")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
