import pandas as pd
import numpy as np
from typing import Dict, Tuple, List
from indicators import TechnicalIndicators
from config import CONFIDENCE_THRESHOLDS

class StrategyAnalyzer:
    def __init__(self):
        self.indicators = TechnicalIndicators()
    
    def analyze_market_structure_signals(self, market_structure: Dict) -> Dict:
        """
        Analyze market structure signals for long/short bias
        """
        signals = {
            'long_score': 0,
            'short_score': 0,
            'signals': []
        }
        
        trend = market_structure.get('trend', 'undefined')
        bos_bullish = market_structure.get('bos_bullish', False)
        bos_bearish = market_structure.get('bos_bearish', False)
        choch_bullish = market_structure.get('choch_bullish', False)
        choch_bearish = market_structure.get('choch_bearish', False)
        
        # Trend analysis
        if trend == 'bullish':
            signals['long_score'] += 20
            signals['signals'].append('Bullish trend detected')
        elif trend == 'bearish':
            signals['short_score'] += 20
            signals['signals'].append('Bearish trend detected')
        
        # BOS signals
        if bos_bullish:
            signals['long_score'] += 15
            signals['signals'].append('Bullish BOS detected')
        if bos_bearish:
            signals['short_score'] += 15
            signals['signals'].append('Bearish BOS detected')
        
        # CHoCH signals
        if choch_bullish:
            signals['long_score'] += 25
            signals['signals'].append('Bullish CHoCH detected')
        if choch_bearish:
            signals['short_score'] += 25
            signals['signals'].append('Bearish CHoCH detected')
        
        return signals
    
    def analyze_vortex_signals(self, df: pd.DataFrame) -> Dict:
        """
        Analyze Vortex Indicator signals
        """
        signals = {
            'long_score': 0,
            'short_score': 0,
            'signals': []
        }
        
        if len(df) < 2:
            return signals
        
        current_vi_plus = df['vi_plus'].iloc[-1]
        current_vi_minus = df['vi_minus'].iloc[-1]
        prev_vi_plus = df['vi_plus'].iloc[-2]
        prev_vi_minus = df['vi_minus'].iloc[-2]
        
        # VI+ crosses above VI- (bullish)
        if current_vi_plus > current_vi_minus and prev_vi_plus <= prev_vi_minus:
            signals['long_score'] += 20
            signals['signals'].append('VI+ crossed above VI- (bullish)')
        
        # VI- crosses above VI+ (bearish)
        elif current_vi_minus > current_vi_plus and prev_vi_minus <= prev_vi_plus:
            signals['short_score'] += 20
            signals['signals'].append('VI- crossed above VI+ (bearish)')
        
        # Strong VI+ (bullish momentum)
        if current_vi_plus > 1.1:
            signals['long_score'] += 10
            signals['signals'].append('Strong VI+ momentum')
        
        # Strong VI- (bearish momentum)
        if current_vi_minus > 1.1:
            signals['short_score'] += 10
            signals['signals'].append('Strong VI- momentum')
        
        return signals
    
    def analyze_rsi_signals(self, df: pd.DataFrame, rsi_divergence: Dict) -> Dict:
        """
        Analyze RSI signals including divergence
        """
        signals = {
            'long_score': 0,
            'short_score': 0,
            'signals': []
        }
        
        if len(df) < 1:
            return signals
        
        current_rsi = df['rsi'].iloc[-1]
        
        # RSI divergence signals
        if rsi_divergence.get('hidden_bullish', False):
            signals['long_score'] += 25
            signals['signals'].append('Hidden bullish RSI divergence')
        
        if rsi_divergence.get('hidden_bearish', False):
            signals['short_score'] += 25
            signals['signals'].append('Hidden bearish RSI divergence')
        
        if rsi_divergence.get('regular_bullish', False):
            signals['long_score'] += 30
            signals['signals'].append('Regular bullish RSI divergence')
        
        if rsi_divergence.get('regular_bearish', False):
            signals['short_score'] += 30
            signals['signals'].append('Regular bearish RSI divergence')
        
        # RSI level signals
        if current_rsi > 50:
            signals['long_score'] += 5
            signals['signals'].append('RSI above 50 (bullish)')
        elif current_rsi < 50:
            signals['short_score'] += 5
            signals['signals'].append('RSI below 50 (bearish)')
        
        # RSI extreme levels
        if current_rsi < 30:
            signals['long_score'] += 10
            signals['signals'].append('RSI oversold (< 30)')
        elif current_rsi > 70:
            signals['short_score'] += 10
            signals['signals'].append('RSI overbought (> 70)')
        
        return signals
    
    def analyze_volume_signals(self, df: pd.DataFrame) -> Dict:
        """
        Analyze volume-based signals
        """
        signals = {
            'long_score': 0,
            'short_score': 0,
            'signals': []
        }
        
        if len(df) < 1:
            return signals
        
        current_volume_spike = df['volume_spike'].iloc[-1]
        current_volume = df['volume'].iloc[-1]
        avg_volume = df['volume'].rolling(window=20).mean().iloc[-1]
        
        # Volume spike confirmation
        if current_volume_spike:
            signals['long_score'] += 5
            signals['short_score'] += 5
            signals['signals'].append('Volume spike detected')
        
        # High volume relative to average
        if current_volume > avg_volume * 1.5:
            signals['long_score'] += 3
            signals['short_score'] += 3
            signals['signals'].append('High volume activity')
        
        return signals
    
    def calculate_confidence_level(self, score: int) -> Tuple[str, str]:
        """
        Calculate confidence level based on score
        """
        if score >= CONFIDENCE_THRESHOLDS['high']:
            return 'High', '🟢'
        elif score >= CONFIDENCE_THRESHOLDS['medium']:
            return 'Medium', '🟡'
        elif score >= CONFIDENCE_THRESHOLDS['low']:
            return 'Low', '🔴'
        else:
            return 'Very Low', '⚫'
    
    def analyze_strategy(self, df: pd.DataFrame, market_analysis: Dict) -> Dict:
        """
        Complete strategy analysis combining all indicators
        """
        # Analyze each indicator
        market_structure_signals = self.analyze_market_structure_signals(market_analysis)
        vortex_signals = self.analyze_vortex_signals(df)
        rsi_signals = self.analyze_rsi_signals(df, market_analysis)
        volume_signals = self.analyze_volume_signals(df)
        
        # Combine all signals
        long_score = (
            market_structure_signals['long_score'] +
            vortex_signals['long_score'] +
            rsi_signals['long_score'] +
            volume_signals['long_score']
        )
        
        short_score = (
            market_structure_signals['short_score'] +
            vortex_signals['short_score'] +
            rsi_signals['short_score'] +
            volume_signals['short_score']
        )
        
        # Calculate confidence levels
        long_confidence, long_emoji = self.calculate_confidence_level(long_score)
        short_confidence, short_emoji = self.calculate_confidence_level(short_score)
        
        # Combine all signals
        all_signals = (
            market_structure_signals['signals'] +
            vortex_signals['signals'] +
            rsi_signals['signals'] +
            volume_signals['signals']
        )
        
        # Determine overall bias
        if long_score > short_score + 10:
            overall_bias = 'LONG'
            bias_emoji = '📈'
        elif short_score > long_score + 10:
            overall_bias = 'SHORT'
            bias_emoji = '📉'
        else:
            overall_bias = 'NEUTRAL'
            bias_emoji = '➡️'
        
        return {
            'long_score': long_score,
            'short_score': short_score,
            'long_confidence': long_confidence,
            'short_confidence': short_confidence,
            'long_emoji': long_emoji,
            'short_emoji': short_emoji,
            'overall_bias': overall_bias,
            'bias_emoji': bias_emoji,
            'signals': all_signals,
            'market_structure': market_analysis,
            'current_price': df['close'].iloc[-1] if len(df) > 0 else None,
            'price_change': self.calculate_price_change(df) if len(df) > 1 else 0
        }
    
    def calculate_price_change(self, df: pd.DataFrame) -> float:
        """
        Calculate price change percentage
        """
        if len(df) < 2:
            return 0
        
        current_price = df['close'].iloc[-1]
        previous_price = df['close'].iloc[-2]
        
        return ((current_price - previous_price) / previous_price) * 100 