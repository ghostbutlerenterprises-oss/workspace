#!/usr/bin/env python3
"""
Polymarket Opportunity Scanner
Monitors markets for trading opportunities using Gamma API
"""

import requests
import json
from datetime import datetime

class PolymarketScanner:
    def __init__(self):
        self.base_url = "https://gamma-api.polymarket.com"
        
    def get_markets(self, limit=50):
        """Fetch active markets from Gamma API"""
        url = f"{self.base_url}/markets?active=true&closed=false&limit={limit}"
        try:
            response = requests.get(url, timeout=10)
            return response.json()
        except Exception as e:
            print(f"Error fetching markets: {e}")
            return []
    
    def analyze_opportunities(self, markets):
        """Identify trading opportunities"""
        opportunities = []
        
        for market in markets:
            # Get market data
            volume = float(market.get('volume', 0))
            liquidity = float(market.get('liquidity', 0))
            question = market.get('question', 'Unknown')
            
            # Parse outcome prices (YES price is first in array)
            outcome_prices = market.get('outcomePrices', '["0", "0"]')
            try:
                prices = json.loads(outcome_prices)
                yes_price = float(prices[0]) if len(prices) > 0 else 0
            except:
                yes_price = 0
            
            # Opportunity criteria: High volume + reasonable liquidity + price not at extremes
            if volume > 100000 and liquidity > 5000 and 0.10 < yes_price < 0.90:
                opportunities.append({
                    'market': question,
                    'yes_price': yes_price,
                    'volume': volume,
                    'liquidity': liquidity,
                    'end_date': market.get('endDate', 'N/A'),
                    'url': f"https://polymarket.com/event/{market.get('slug', '')}",
                    'opportunity_score': self._calculate_score(volume, liquidity, yes_price)
                })
        
        return sorted(opportunities, key=lambda x: x['opportunity_score'], reverse=True)
    
    def _calculate_score(self, volume, liquidity, price):
        """Calculate opportunity score"""
        # High volume + good liquidity + price near 0.5 = good opportunity
        volume_score = min(volume / 1000000, 1.0)  # Max 1M volume
        liquidity_score = min(liquidity / 50000, 1.0)  # Max 50k liquidity
        price_score = 1.0 - abs(price - 0.5) * 2  # Max at 0.5
        return (volume_score * 0.4 + liquidity_score * 0.3 + price_score * 0.3)
    
    def get_market_details(self, market_id):
        """Get detailed market info"""
        url = f"{self.base_url}/markets/{market_id}"
        try:
            response = requests.get(url, timeout=10)
            return response.json()
        except Exception as e:
            print(f"Error fetching market details: {e}")
            return None

if __name__ == "__main__":
    scanner = PolymarketScanner()
    print("Fetching markets from Polymarket...")
    markets = scanner.get_markets(limit=100)
    
    if not markets:
        print("No markets found or error occurred.")
        exit(1)
    
    print(f"Analyzing {len(markets)} markets...")
    opportunities = scanner.analyze_opportunities(markets)
    
    print("\n" + "="*80)
    print("POLYMARKET TRADING OPPORTUNITIES")
    print("="*80)
    
    for i, opp in enumerate(opportunities[:10], 1):
        print(f"\n{i}. {opp['market'][:70]}{'...' if len(opp['market']) > 70 else ''}")
        print(f"   YES Price: ${opp['yes_price']:.3f} (Implied: {opp['yes_price']*100:.1f}%)")
        print(f"   Volume: ${opp['volume']:,.0f} | Liquidity: ${opp['liquidity']:,.0f}")
        print(f"   Ends: {opp['end_date'][:10] if opp['end_date'] != 'N/A' else 'N/A'}")
        print(f"   Opportunity Score: {opp['opportunity_score']:.2f}/1.0")
        print(f"   URL: {opp['url']}")
    
    if not opportunities:
        print("\nNo high-opportunity markets found matching criteria.")
        print("Try adjusting volume/liquidity thresholds.")
