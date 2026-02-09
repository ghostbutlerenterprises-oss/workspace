#!/usr/bin/env python3
"""
Polymarket Opportunity Scanner
Monitors markets for trading opportunities
"""

import requests
import json
from datetime import datetime

class PolymarketScanner:
    def __init__(self):
        self.base_url = "https://polymarket.com/api"
        
    def get_markets(self, limit=50):
        """Fetch active markets"""
        url = f"{self.base_url}/markets?active=true&limit={limit}"
        try:
            response = requests.get(url, timeout=10)
            return response.json()
        except:
            return []
    
    def analyze_opportunities(self, markets):
        """Identify trading opportunities"""
        opportunities = []
        
        for market in markets:
            # Look for markets with high volume and price movement
            volume = market.get('volume', 0)
            yes_price = market.get('outcomes', [{}])[0].get('price', 0)
            
            # Opportunity criteria
            if volume > 100000 and 0.15 < yes_price < 0.85:
                opportunities.append({
                    'market': market.get('question'),
                    'yes_price': yes_price,
                    'volume': volume,
                    'end_date': market.get('endDate'),
                    'opportunity_score': self._calculate_score(volume, yes_price)
                })
        
        return sorted(opportunities, key=lambda x: x['opportunity_score'], reverse=True)
    
    def _calculate_score(self, volume, price):
        """Calculate opportunity score"""
        # High volume + price near 0.5 = good liquidity and uncertainty
        volume_score = min(volume / 1000000, 1)  # Max 1M volume
        price_score = 1 - abs(price - 0.5) * 2  # Max at 0.5
        return volume_score * price_score

if __name__ == "__main__":
    scanner = PolymarketScanner()
    markets = scanner.get_markets()
    opportunities = scanner.analyze_opportunities(markets)
    
    print("=== POLYMARKET OPPORTUNITIES ===")
    for opp in opportunities[:10]:
        print(f"\n{opp['market']}")
        print(f"  YES Price: ${opp['yes_price']:.2f}")
        print(f"  Volume: ${opp['volume']:,.0f}")
        print(f"  Ends: {opp['end_date']}")
        print(f"  Score: {opp['opportunity_score']:.2f}")
