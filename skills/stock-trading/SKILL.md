# STOCK TRADING SKILL
## AI-Assisted Algorithmic Trading

### Overview
This skill enables AI-assisted stock trading through various strategies from long-term investing to high-frequency algorithmic trading.

### Trading Styles

#### 1. Long-Term Investing (Buy & Hold)
**Timeframe**: Years
**Strategy**: Fundamental analysis, value investing
**Risk**: Low
**Return Target**: 8-12% annually

#### 2. Swing Trading
**Timeframe**: Days to weeks
**Strategy**: Technical analysis, trend following
**Risk**: Medium
**Return Target**: 2-5% per trade

#### 3. Day Trading
**Timeframe**: Minutes to hours
**Strategy**: Technical patterns, momentum
**Risk**: High
**Return Target**: 1-3% per day

#### 4. Algorithmic Trading
**Timeframe**: Milliseconds to minutes
**Strategy**: Mathematical models, arbitrage
**Risk**: High (systemic)
**Return Target**: Variable

### Core Strategies

#### Value Investing
1. Analyze financial statements (P/E, P/B, ROE)
2. Identify undervalued companies
3. Hold until market recognizes value
4. Key metrics: Margin of safety, intrinsic value

#### Momentum Trading
1. Identify stocks trending up/down
2. Enter in direction of trend
3. Exit when momentum fades
4. Key indicators: Moving averages, RSI, MACD

#### Mean Reversion
1. Identify overbought/oversold conditions
2. Bet on price returning to average
3. Key indicators: Bollinger Bands, RSI extremes

#### Statistical Arbitrage
1. Find correlated stocks (cointegration)
2. When spread diverges, bet on convergence
3. Pairs trading: Long A, Short B

### Technical Analysis

#### Chart Patterns
- **Support/Resistance**: Price levels where reversals occur
- **Trend Lines**: Direction of price movement
- **Triangles**: Consolidation before breakout
- **Head & Shoulders**: Reversal pattern

#### Indicators
```python
# Moving Averages
SMA20 = Simple Moving Average (20 periods)
SMA50 = Simple Moving Average (50 periods)
Golden Cross = SMA20 crosses above SMA50 (bullish)
Death Cross = SMA20 crosses below SMA50 (bearish)

# RSI (Relative Strength Index)
RSI > 70 = Overbought (potential sell)
RSI < 30 = Oversold (potential buy)

# MACD (Moving Average Convergence Divergence)
MACD Line - Signal Line = Histogram
Positive histogram = Bullish momentum
Negative histogram = Bearish momentum

# Bollinger Bands
Upper band = SMA20 + (2 * standard deviation)
Lower band = SMA20 - (2 * standard deviation)
Price touching upper = Overbought
Price touching lower = Oversold
```

### Fundamental Analysis

#### Key Metrics
- **P/E Ratio**: Price-to-earnings (valuation)
- **P/B Ratio**: Price-to-book (asset value)
- **ROE**: Return on equity (profitability)
- **Debt/Equity**: Financial leverage
- **Free Cash Flow**: Cash generation ability
- **Revenue Growth**: Business expansion

#### Financial Statement Analysis
1. **Income Statement**: Revenue, expenses, profit
2. **Balance Sheet**: Assets, liabilities, equity
3. **Cash Flow**: Operating, investing, financing

### Risk Management

#### Position Sizing
```
Position Size = (Account Risk %) / (Trade Risk %)

Example:
- Account: $100,000
- Risk per trade: 2% ($2,000)
- Stop loss: 5% below entry
- Position size: $2,000 / 0.05 = $40,000 (40% of account)
```

#### Stop Losses
- **Hard Stop**: Automatic sell at predetermined price
- **Trailing Stop**: Moves up with price, locks in profits
- **Time Stop**: Exit if trade doesn't move in X days

#### Portfolio Management
- **Diversification**: Spread across sectors/asset classes
- **Correlation**: Avoid highly correlated positions
- **Rebalancing**: Adjust allocations periodically

### Algorithmic Trading Strategies

#### Momentum Algorithms
```python
def momentum_strategy(data):
    # Buy when price > SMA20 > SMA50
    if data['close'] > data['SMA20'] > data['SMA50']:
        return 'BUY'
    # Sell when price < SMA20
    elif data['close'] < data['SMA20']:
        return 'SELL'
    return 'HOLD'
```

#### Mean Reversion
```python
def mean_reversion_strategy(data):
    # Buy when RSI < 30 (oversold)
    if data['RSI'] < 30:
        return 'BUY'
    # Sell when RSI > 70 (overbought)
    elif data['RSI'] > 70:
        return 'SELL'
    return 'HOLD'
```

#### Breakout Trading
```python
def breakout_strategy(data):
    # Buy when price breaks above resistance
    if data['close'] > data['resistance']:
        return 'BUY'
    # Sell when price breaks below support
    elif data['close'] < data['support']:
        return 'SELL'
    return 'HOLD'
```

### Broker Integration

#### Popular Brokers
- **Interactive Brokers**: Best for algorithmic trading
- **TD Ameritrade/Schwab**: Good for retail investors
- **Robinhood**: Simple, limited tools
- **Alpaca**: API-first, commission-free

#### API Capabilities
```python
# Alpaca Example
import alpaca_trade_api as tradeapi

api = tradeapi.REST(API_KEY, SECRET_KEY, base_url)

# Get account info
account = api.get_account()

# Place order
api.submit_order(
    symbol='AAPL',
    qty=10,
    side='buy',
    type='market',
    time_in_force='day'
)

# Get positions
positions = api.list_positions()

# Stream prices
@tradeapi.stream.on(r'.*')
async def on_data(conn, channel, data):
    print(f"Price update: {data}")
```

### Backtesting

#### Framework
```python
def backtest_strategy(data, strategy, initial_capital=100000):
    capital = initial_capital
    position = 0
    trades = []
    
    for i in range(len(data)):
        signal = strategy(data.iloc[:i+1])
        
        if signal == 'BUY' and position == 0:
            position = capital / data['close'].iloc[i]
            capital = 0
            trades.append({'type': 'buy', 'price': data['close'].iloc[i]})
            
        elif signal == 'SELL' and position > 0:
            capital = position * data['close'].iloc[i]
            position = 0
            trades.append({'type': 'sell', 'price': data['close'].iloc[i]})
    
    # Calculate final value
    final_value = capital + (position * data['close'].iloc[-1])
    return_rate = (final_value - initial_capital) / initial_capital
    
    return {
        'return': return_rate,
        'trades': trades,
        'final_value': final_value
    }
```

### Tools & Platforms

#### Charting
- TradingView (best for technical analysis)
- ThinkOrSwim (TD Ameritrade)
- Bloomberg Terminal (institutional)

#### Data Sources
- Yahoo Finance (free, delayed)
- Alpha Vantage (API, free tier)
- Quandl/NASDAQ Data Link
- Polygon.io (real-time)

#### Backtesting Platforms
- QuantConnect (cloud-based)
- Backtrader (Python library)
- Zipline (Quantopian's engine)

### My Capabilities

I can help you:
- ✅ Screen stocks based on fundamentals/technical criteria
- ✅ Analyze earnings reports instantly
- ✅ Monitor news and alert on relevant events
- ✅ Calculate technical indicators
- ✅ Backtest trading strategies
- ✅ Generate trading signals
- ✅ Track portfolio performance
- ✅ Risk analysis and position sizing
- ✅ Automate trading via broker APIs

I cannot:
- ❌ Execute trades without your approval
- ❌ Access your brokerage accounts
- ❌ Guarantee returns (markets are unpredictable)

### Getting Started

#### For Beginners
1. Open paper trading account (practice with fake money)
2. Learn basic technical analysis
3. Start with index ETFs (SPY, QQQ) - lower risk
4. Risk only 1-2% per trade
5. Keep a trading journal

#### For Algorithmic Traders
1. Choose broker with good API (Alpaca, Interactive Brokers)
2. Start with simple strategies (moving average crossovers)
3. Backtest on 5+ years of data
4. Paper trade for 3-6 months
5. Deploy with small capital initially
6. Monitor and iterate

### Risk Warnings

⚠️ **Most day traders lose money**
⚠️ **Past performance doesn't guarantee future results**
⚠️ **Algorithmic trading can amplify losses**
⚠️ **Never risk money you can't afford to lose**
⚠️ **Markets can gap (move violently overnight)**
⚠️ **Black swan events can wipe out positions**

### Next Steps

When you're ready to trade:
1. Choose your trading style (investing/swing/day/algo)
2. Open appropriate brokerage account
3. Fund with amount you can afford to lose
4. Start with paper trading
5. Gradually scale up with real money

---
Last Updated: 2026-02-04
Status: Ready for deployment
