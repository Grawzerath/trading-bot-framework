"""Trading Bot — Streamlit Web UI.

Run: streamlit run examples/trading_bot/ui.py
"""
import sys
import random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

import streamlit as st
from app import StrategyEngine, RiskManager, MarketData, Signal

st.set_page_config(page_title="Trading Bot", page_icon="📈", layout="wide")
st.title("📈 Trading Bot Framework")
st.caption("Strategy backtesting + risk management + AI market analysis.")

# Sidebar
with st.sidebar:
    st.header("Strategy Settings")
    fast_period = st.slider("Fast SMA Period", 5, 30, 10)
    slow_period = st.slider("Slow SMA Period", 10, 50, 20)
    balance = st.number_input("Account Balance ($)", 1000, 100000, 10000, step=1000)
    risk_pct = st.slider("Max Risk per Trade (%)", 0.5, 5.0, 2.0, step=0.5)
    n_candles = st.slider("Backtest Candles", 30, 200, 50)
    seed = st.number_input("Random Seed", 1, 999, 42)

# Generate sample data
random.seed(seed)
price = 50000.0
candles = []
for i in range(n_candles):
    change = random.uniform(-0.02, 0.02)
    price *= (1 + change)
    candles.append(MarketData(
        timestamp=f"2026-04-{(i % 28) + 1:02d}",
        open=price, high=price * 1.01, low=price * 0.99,
        close=price, volume=random.uniform(100, 1000),
    ))

# Run backtest
if st.button("Run Backtest", type="primary"):
    engine = StrategyEngine()
    risk_mgr = RiskManager(max_risk_pct=risk_pct)
    signals = []

    for i in range(slow_period, len(candles)):
        signal = engine.sma_cross(candles[:i+1], fast=fast_period, slow=slow_period)
        if signal.direction != "HOLD":
            signals.append(signal)

    # Price Chart
    st.subheader("Price Chart")
    prices = [c.close for c in candles]
    st.line_chart(prices)

    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Candles", len(candles))
    col2.metric("Signals", len(signals))
    buy_count = sum(1 for s in signals if s.direction == "BUY")
    sell_count = sum(1 for s in signals if s.direction == "SELL")
    col3.metric("BUY Signals", buy_count)
    col4.metric("SELL Signals", sell_count)

    # Signal Table
    st.subheader("Signals")
    signal_data = [
        {"Time": s.timestamp, "Direction": s.direction,
         "Strength": f"{s.strength:.1f}", "Reason": s.reason[:60]}
        for s in signals[-10:]
    ]
    st.dataframe(signal_data, use_container_width=True)

    # Risk Calculator
    st.subheader("Risk Calculator")
    if candles:
        last_price = candles[-1].close
        pos = risk_mgr.calculate_position(last_price, balance, stop_pct=risk_pct)
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Entry Price", f"${last_price:,.0f}")
        col2.metric("Position Size", f"{pos['size']:.4f}")
        col3.metric("Stop Loss", f"${pos['stop_loss']:,.0f}")
        col4.metric("Take Profit", f"${pos['take_profit']:,.0f}")
        st.info(f"Risk per trade: ${pos['risk_amount']:.0f} ({risk_pct}% of ${balance:,})")
