# Trading Bot Framework

Crypto trading bot with strategy engine, risk management, and Claude AI market analysis.

## Features

- **Strategy Engine** — SMA crossover, extensible strategy interface
- **Risk Management** — Position sizing, stop-loss, take-profit, max drawdown
- **Market Data** — WebSocket real-time feed (mock for demo)
- **Claude AI Analysis** — Market sentiment and trend analysis
- **Backtesting** — Test strategies on historical data

## Quick Start

```bash
python app.py backtest           # Run demo backtest
python app.py analyze "BTC outlook"  # Claude market analysis
```

## Architecture

```
Market Data (WebSocket) → Candles
    → Strategy Engine (SMA cross, RSI, etc.)
    → Signal (BUY/SELL/HOLD)
    → Risk Manager (position size, SL/TP)
    → Order Execution (mock/live)
    → Claude AI (market analysis, sentiment)
```

## Risk Management

- Max 2% capital risk per trade
- Stop-loss: 2% below entry
- Take-profit: 4% above entry (2:1 R/R)
- Max 3 concurrent positions

## Tech Stack

- **Claude API** — Market analysis and sentiment
- **WebSocket** — Real-time price data
- **Forge Framework** — AgentLoop + risk patterns

## Built With

[Forge Framework](https://github.com/Grawzerath/forge-framework)
