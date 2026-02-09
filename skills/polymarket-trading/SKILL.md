# POLYMARKET TRADING SKILL
## AI-Assisted Prediction Market Trading

### What is Polymarket?
Polymarket is the world's largest prediction market where users trade on the outcome of future events using USDC (cryptocurrency stablecoin pegged to USD).

### Key Concepts

#### 1. How It Works
- **Markets**: Questions about future events ("Will X happen by Y date?")
- **Shares**: Binary outcomes (YES/NO) priced $0.00 - $1.00
- **Resolution**: Winning shares pay $1.00, losing shares pay $0
- **Trading**: Buy low, sell high before resolution

#### 2. Price = Probability
- YES share at $0.18 = 18% market believes event will happen
- If event occurs: $0.18 → $1.00 (455% return)
- If event fails: $0.18 → $0 (100% loss)

#### 3. Making Money
**Strategy 1: Buy and Hold**
- Buy YES shares when you believe probability is higher than market price
- Hold until resolution or price target

**Strategy 2: Market Making**
- Buy low, sell high before resolution
- Profit from price swings as news develops

**Strategy 3: Arbitrage**
- Find correlated markets with mispriced probabilities
- Buy undervalued, sell overvalued

### Trading Strategies

#### Information Edge Strategy
1. Monitor news sources faster than market
2. Trade immediately on breaking news
3. Exit when price reflects new information

#### Statistical Arbitrage
1. Identify markets with correlated outcomes
2. When one moves, predict movement in others
3. Execute paired trades

#### Event-Driven
1. Trade around scheduled events (debates, earnings, elections)
2. Volatility creates opportunity
3. Exit before event uncertainty resolves

### Risk Management

#### Position Sizing
- Never risk more than 2-5% per trade
- Diversify across uncorrelated markets
- Keep 50% cash reserve for opportunities

#### Stop Losses
- Set mental stop at 20-30% loss
- Don't marry your positions
- Cut losers quickly, let winners run

#### Kelly Criterion
Optimal bet size = (bp - q) / b
Where:
- b = odds received (decimal)
- p = probability of win
- q = probability of loss (1-p)

### API Integration (For Automation)

#### Key Endpoints
```
GET /markets - List all markets
GET /markets/{id} - Market details
GET /prices/{market_id} - Current prices
POST /trade - Execute trade
GET /portfolio - Current positions
```

#### Automation Opportunities
1. **News Scanner**: Monitor Twitter/news → Auto-trade on keywords
2. **Arbitrage Bot**: Find price discrepancies across markets
3. **Market Maker**: Provide liquidity, earn spread
4. **Sentiment Analyzer**: Track social media sentiment → Predict price moves

### Tools & Resources

#### Data Sources
- Polymarket API (real-time prices)
- Twitter/X API (sentiment)
- News APIs (breaking events)
- Prediction market aggregators

#### Analysis Tools
- TradingView (charts)
- Python/pandas (data analysis)
- Custom dashboards

### Getting Started

#### Setup
1. Create Polymarket account
2. Deposit USDC (Polygon network)
3. Start with small positions ($50-100)
4. Paper trade first (track hypothetical trades)

#### First Trades
1. Pick markets you understand (politics, sports you follow)
2. Start with 1-2 markets
3. Track your thesis and results
4. Scale up gradually

### Advanced Strategies

#### Correlation Trading
When Market A resolves YES, Market B has 80% chance of YES
- If A resolves YES and B is at 50%, buy B

#### Market Inefficiencies
- Look for markets with low liquidity (easier to find mispricings)
- Trade around resolution uncertainty
- Time decay trades (as deadline approaches)

#### Information Asymmetry
- Use AI to analyze news faster than market
- Process earnings reports, legal filings instantly
- Geographic arbitrage (news breaks in different time zones)

### Risks & Warnings

⚠️ **Market Risk**: Prices can move against you rapidly
⚠️ **Liquidity Risk**: Hard to exit large positions in small markets
⚠️ **Resolution Risk**: Unclear resolutions, disputes
⚠️ **Regulatory Risk**: Crypto/prediction markets face uncertain regulation
⚠️ **Counterparty Risk**: Platform risk (though Polymarket is established)

### My Capabilities

I can help you:
- ✅ Monitor markets and alert on opportunities
- ✅ Analyze news and predict price impact
- ✅ Calculate optimal position sizes
- ✅ Track your portfolio performance
- ✅ Identify arbitrage opportunities
- ✅ Automate trading strategies (via API)
- ✅ Backtest strategies on historical data

I cannot:
- ❌ Guarantee profits (markets are unpredictable)
- ❌ Access your funds (you control all trading)
- ❌ Make trades without your approval

---
Last Updated: 2026-02-04
Status: Ready for deployment
