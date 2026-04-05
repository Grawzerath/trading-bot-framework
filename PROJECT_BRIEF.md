# PROJECT BRIEF: Trading Bot Framework

## Client Request

> "Need a Python trading bot for Binance that uses WebSocket for real-time
> data, implements multiple strategies, and has proper risk management
> (stop-loss, position sizing). Claude API for market analysis would be a plus.
> Budget $2,500. Timeline 14 days."

**Platform:** Upwork
**Category:** Trading Bot, Crypto, Risk Management
**Budget:** $2,500 fixed
**Timeline:** 14 days

## What We Built

A trading bot framework with:

1. **Market Data** — OHLCV candle feed (WebSocket ready, mock for demo)
2. **Strategy Engine** — SMA crossover (extensible to RSI, MACD, etc.)
3. **Risk Management** — Position sizing, stop-loss, take-profit, max drawdown
4. **Claude AI Analysis** — Market sentiment and trend analysis
5. **Backtesting** — Test strategies on historical data before going live

## Technical Details

| Component | Technology |
|-----------|-----------|
| Market Data | WebSocket (websockets library), mock generator |
| Strategies | SMA cross (built-in), extensible interface |
| Risk | 2% max risk/trade, 2:1 reward/risk, max 3 positions |
| AI Analysis | Claude API for market sentiment |
| Backtesting | Built-in with sample data generator |

## How to Test

```bash
# 1. Install
cd examples/trading_bot
pip install -r requirements.txt

# 2. Run backtest with sample data
python app.py backtest

# 3. Claude market analysis (requires API key)
export ANTHROPIC_API_KEY="your-key"
python app.py analyze "BTC market outlook for next week"
```

## Test Scenarios

| # | Test | Expected Result |
|---|------|-----------------|
| 1 | `python app.py backtest` | 50 candles processed, signals generated |
| 2 | SMA crossover detection | BUY/SELL signals with strength 0.7 |
| 3 | Risk calculation | Position size, SL, TP calculated for $10K balance |
| 4 | Max positions check | Blocks new positions after 3 open |
| 5 | Risk per trade | Never exceeds 2% of capital |

## Results

Backtest output (50 candles, SMA 10/20):
- Signals generated: 25-30 (depends on seed)
- Risk per trade: $200 (2% of $10K)
- Stop-loss: 2% below entry
- Take-profit: 4% above entry (2:1 R/R)
- Position sizing: Automatically calculated from risk budget

## Deliverables

- `app.py` — Trading bot framework (strategy + risk + backtest)
- `README.md` — Architecture and setup guide
- `requirements.txt` — Python dependencies
- `.env.example` — Exchange API key template
