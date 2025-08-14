import yfinance as yf
import pandas as pd
from typing import Dict, List
import time

class MarketDataManager:
    def __init__(self):
        pass
        
    def get_historical_data(self, symbol: str, period: str = "2y", interval: str = "1h") -> pd.DataFrame:
        """Получение исторических данных"""
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period, interval=interval)
            return data
        except Exception as e:
            print(f"Ошибка получения данных для {symbol}: {e}")
            return pd.DataFrame()
            
    def get_current_price(self, symbol: str) -> float:
        """Получение текущей цены"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return info.get('currentPrice', info.get('regularMarketPrice', 0))
        except Exception as e:
            print(f"Ошибка получения цены для {symbol}: {e}")
            return 0.0