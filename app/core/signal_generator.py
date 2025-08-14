import numpy as np
from typing import Dict, Tuple
from models.signal_model import Signal

class SignalGenerator:
    def __init__(self):
        pass
        
    def generate_signal(self, news_importance: float, 
                       market_ Dict, 
                       technical_analysis: Dict) -> Signal:
        """Генерация сигнала"""
        # Взвешенная оценка
        ta_score = self._calculate_ta_score(technical_analysis)
        news_score = news_importance
        
        combined_score = (news_score * 0.6) + (ta_score * 0.4)
        
        # Определение направления
        direction = self._determine_direction(combined_score, technical_analysis)
        
        signal = Signal(
            direction=direction,
            confidence=combined_score,
            price_target=self._calculate_target_price(market_data, direction),
            stop_loss=self._calculate_stop_loss(market_data, direction),
            explanation=f"Новость: {news_importance:.2f}, ТА: {ta_score:.2f}"
        )
        
        return signal
        
    def _calculate_ta_score(self, ta_ Dict) -> float:
        """Расчет оценки технического анализа"""
        rsi = ta_data.get('RSI', 50)
        macd = ta_data.get('MACD', 0)
        stoch = ta_data.get('STOCH_K', 50)
        
        # Простая логика оценки
        score = 0
        if 30 <= rsi <= 70:
            score += 0.3
        elif rsi < 30:
            score += 0.7
        elif rsi > 70:
            score += 0.1
            
        if macd > 0:
            score += 0.3
        elif macd < 0:
            score -= 0.3
            
        return min(max(score, 0), 1.0)
        
    def _determine_direction(self, score: float, ta_ Dict) -> str:
        """Определение направления сигнала"""
        if score > 0.7:
            return "BUY"
        elif score < 0.3:
            return "SELL"
        else:
            return "NEUTRAL"
            
    def _calculate_target_price(self, market_ Dict, direction: str) -> float:
        """Расчет целевой цены"""
        current_price = market_data.get('current_price', 0)
        volatility = market_data.get('volatility', 0.02)
        
        if direction == "BUY":
            return current_price * (1 + volatility)
        elif direction == "SELL":
            return current_price * (1 - volatility)
        return current_price
        
    def _calculate_stop_loss(self, market_data: Dict, direction: str) -> float:
        """Расчет стоп-лосса"""
        current_price = market_data.get('current_price', 0)
        volatility = market_data.get('volatility', 0.02)
        
        if direction == "BUY":
            return current_price * (1 - volatility * 0.5)
        elif direction == "SELL":
            return current_price * (1 + volatility * 0.5)
        return current_price