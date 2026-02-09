#!/usr/bin/env python3
"""
Stock Screener
Finds stocks matching trading criteria
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

class StockScreener:
    def __init__(self):
        self.watchlist = ['SPY', 'QQQ', 'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA']
    
    def get_technical_indicators(self, ticker, period='3mo'):
        """Calculate technical indicators"""
        try:
            stock = yf.Ticker(ticker)
            data = stock.history(period=period)
            
            if len(data) < 50:
                return None
            
            # Moving averages
            data['SMA20'] = data['Close'].rolling(window=20).mean()
            data['SMA50'] = data['Close'].rolling(window=50).mean()
            
            # RSI
            delta = data['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            data['RSI'] = 100 - (100 / (1 + rs))
            
            # Bollinger Bands
            data['BB_middle'] = data['Close'].rolling(window=20).mean()
            data['BB_std'] = data['Close'].rolling(window=20).std()
            data['BB_upper'] = data['BB_middle'] + (data['BB_std'] * 2)
            data['BB_lower'] = data['BB_middle'] - (data['BB_std'] * 2)
            
            return data.iloc[-1]
        except Exception as e:
            print(f"Error getting data for {ticker}: {e}")
            return None
    
    def find_momentum_stocks(self):
        """Find stocks in uptrend"""
        momentum_stocks = []
        
        for ticker in self.watchlist:
            indicators = self.get_technical_indicators(ticker)
            if indicators is None:
                continue
            
            close = indicators['Close']
            sma20 = indicators['SMA20']
            sma50 = indicators['SMA50']
            rsi = indicators['RSI']
            
            # Momentum criteria
            if close > sma20 > sma50 and 40 < rsi < 70:
                momentum_stocks.append({
                    'ticker': ticker,
                    'price': close,
                    'sma20': sma20,
                    'sma50': sma50,
                    'rsi': rsi,
                    'signal': 'BULLISH MOMENTUM'
                })
        
        return momentum_stocks
    
    def find_oversold_stocks(self):
        """Find oversold stocks (mean reversion)"""
        oversold_stocks = []
        
        for ticker in self.watchlist:
            indicators = self.get_technical_indicators(ticker)
            if indicators is None:
                continue
            
            close = indicators['Close']
            bb_lower = indicators['BB_lower']
            rsi = indicators['RSI']
            
            # Oversold criteria
            if close < bb_lower and rsi < 30:
                oversold_stocks.append({
                    'ticker': ticker,
                    'price': close,
                    'bb_lower': bb_lower,
                    'rsi': rsi,
                    'signal': 'OVERSOLD - POTENTIAL BOUNCE'
                })
        
        return oversold_stocks
    
    def scan_all(self):
        """Run all screens"""
        print("=== STOCK SCREENING RESULTS ===\n")
        
        print("MOMENTUM STOCKS (Trend Following):")
        momentum = self.find_momentum_stocks()
        for stock in momentum:
            print(f"  {stock['ticker']}: ${stock['price']:.2f}")
            print(f"    RSI: {stock['rsi']:.1f} | Signal: {stock['signal']}")
        
        print("\nOVERSOLD STOCKS (Mean Reversion):")
        oversold = self.find_oversold_stocks()
        for stock in oversold:
            print(f"  {stock['ticker']}: ${stock['price']:.2f}")
            print(f"    RSI: {stock['rsi']:.1f} | Signal: {stock['signal']}")

if __name__ == "__main__":
    screener = StockScreener()
    screener.scan_all()
