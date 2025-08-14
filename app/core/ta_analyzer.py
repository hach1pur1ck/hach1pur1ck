import talib
import pandas as pd
import numpy as np
from typing import Dict, List

class TAAnalyzer:
    def __init__(self):
        pass
        
    def calculate_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Расчет технических индикаторов"""
        df['RSI'] = talib.RSI(df['Close'], timeperiod=14)
        df['MACD'], df['MACD_signal'], df['MACD_hist'] = talib.MACD(df['Close'])
        df['BB_upper'], df['BB_middle'], df['BB_lower'] = talib.BBANDS(df['Close'])
        df['STOCH_K'], df['STOCH_D'] = talib.STOCH(df['High'], df['Low'], df['Close'])
        
        return df
        
    def detect_patterns(self, df: pd.DataFrame) -> List[str]:
        """Обнаружение паттернов"""
        patterns = []
        
        # Примеры паттернов
        if self._is_doji(df):
            patterns.append("doji")
        if self._is_hammer(df):
            patterns.append("hammer")
        if self._is_engulfing(df):
            patterns.append("engulfing")
            
        return patterns
        
    def _is_doji(self, df: pd.DataFrame) -> bool:
        """Проверка на Doji"""
        close = df['Close'].iloc[-1]
        open_price = df['Open'].iloc[-1]
        high = df['High'].iloc[-1]
        low = df['Low'].iloc[-1]
        return abs(close - open_price) <= (high - low) * 0.1
        
    def _is_hammer(self, df: pd.DataFrame) -> bool:
        """Проверка на Hammer"""
        close = df['Close'].iloc[-1]
        open_price = df['Open'].iloc[-1]
        high = df['High'].iloc[-1]
        low = df['Low'].iloc[-1]
        body = abs(close - open_price)
        upper_wick = high - max(close, open_price)
        lower_wick = min(close, open_price) - low
        return lower_wick > body * 2 and upper_wick < body * 0.5