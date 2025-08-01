import pandas as pd
import numpy as np
import ta
from typing import Tuple, Dict, List

class TechnicalIndicators:
    def __init__(self):
        pass
    
    def calculate_market_structure(self, df: pd.DataFrame) -> Dict:
        """
        Calculate Market Structure and Break of Structure (BOS) / Change of Character (CHoCH)
        """
        high = df['high'].values
        low = df['low'].values
        close = df['close'].values
        
        # Find swing highs and lows
        swing_highs = []
        swing_lows = []
        
        for i in range(2, len(high) - 2):
            # Swing high
            if high[i] > high[i-1] and high[i] > high[i-2] and high[i] > high[i+1] and high[i] > high[i+2]:
                swing_highs.append((i, high[i]))
            
            # Swing low
            if low[i] < low[i-1] and low[i] < low[i-2] and low[i] < low[i+1] and low[i] < low[i+2]:
                swing_lows.append((i, low[i]))
        
        # Determine trend
        if len(swing_highs) >= 2 and len(swing_lows) >= 2:
            # Higher highs and higher lows = bullish trend
            if swing_highs[-1][1] > swing_highs[-2][1] and swing_lows[-1][1] > swing_lows[-2][1]:
                trend = 'bullish'
            # Lower highs and lower lows = bearish trend
            elif swing_highs[-1][1] < swing_highs[-2][1] and swing_lows[-1][1] < swing_lows[-2][1]:
                trend = 'bearish'
            else:
                trend = 'sideways'
        else:
            trend = 'undefined'
        
        # Check for BOS/CHoCH
        bos_bullish = False
        bos_bearish = False
        choch_bullish = False
        choch_bearish = False
        
        if len(swing_highs) >= 2 and len(swing_lows) >= 2:
            # BOS: New higher high in bullish trend or new lower low in bearish trend
            if trend == 'bullish' and swing_highs[-1][1] > swing_highs[-2][1]:
                bos_bullish = True
            elif trend == 'bearish' and swing_lows[-1][1] < swing_lows[-2][1]:
                bos_bearish = True
            
            # CHoCH: Trend reversal
            if trend == 'bullish' and swing_lows[-1][1] < swing_lows[-2][1]:
                choch_bearish = True
            elif trend == 'bearish' and swing_highs[-1][1] > swing_highs[-2][1]:
                choch_bullish = True
        
        return {
            'trend': trend,
            'bos_bullish': bos_bullish,
            'bos_bearish': bos_bearish,
            'choch_bullish': choch_bullish,
            'choch_bearish': choch_bearish,
            'swing_highs': swing_highs,
            'swing_lows': swing_lows
        }
    
    def calculate_vortex_indicator(self, df: pd.DataFrame, period: int = 20) -> pd.DataFrame:
        """
        Calculate Vortex Indicator (VI)
        """
        high = df['high']
        low = df['low']
        close = df['close']
        
        # True Range
        tr1 = high - low
        tr2 = abs(high - close.shift(1))
        tr3 = abs(low - close.shift(1))
        tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
        
        # Directional Movement
        vm_plus = abs(high - low.shift(1))
        vm_minus = abs(low - high.shift(1))
        
        # Initialize DM+ and DM-
        dm_plus = pd.Series(0, index=df.index)
        dm_minus = pd.Series(0, index=df.index)
        
        # Set DM+ and DM- based on directional movement
        dm_plus[high - high.shift(1) > low.shift(1) - low] = vm_plus[high - high.shift(1) > low.shift(1) - low]
        dm_minus[low.shift(1) - low > high - high.shift(1)] = vm_minus[low.shift(1) - low > high - high.shift(1)]
        
        # Smooth the values
        tr_smooth = tr.rolling(window=period).sum()
        dm_plus_smooth = dm_plus.rolling(window=period).sum()
        dm_minus_smooth = dm_minus.rolling(window=period).sum()
        
        # Calculate VI+ and VI-
        vi_plus = dm_plus_smooth / tr_smooth
        vi_minus = dm_minus_smooth / tr_smooth
        
        df['vi_plus'] = vi_plus
        df['vi_minus'] = vi_minus
        
        return df
    
    def calculate_rsi(self, df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
        """
        Calculate RSI with divergence detection
        """
        df['rsi'] = ta.momentum.RSIIndicator(df['close'], window=period).rsi()
        return df
    
    def detect_rsi_divergence(self, df: pd.DataFrame, lookback: int = 10) -> Dict:
        """
        Detect RSI divergence (regular and hidden)
        """
        if len(df) < lookback * 2:
            return {'regular_bullish': False, 'regular_bearish': False, 
                   'hidden_bullish': False, 'hidden_bearish': False}
        
        price = df['close'].values
        rsi = df['rsi'].values
        
        # Find peaks and troughs in price and RSI
        price_peaks = []
        price_troughs = []
        rsi_peaks = []
        rsi_troughs = []
        
        for i in range(2, len(price) - 2):
            # Price peaks
            if price[i] > price[i-1] and price[i] > price[i-2] and price[i] > price[i+1] and price[i] > price[i+2]:
                price_peaks.append((i, price[i]))
            
            # Price troughs
            if price[i] < price[i-1] and price[i] < price[i-2] and price[i] < price[i+1] and price[i] < price[i+2]:
                price_troughs.append((i, price[i]))
            
            # RSI peaks
            if rsi[i] > rsi[i-1] and rsi[i] > rsi[i-2] and rsi[i] > rsi[i+1] and rsi[i] > rsi[i+2]:
                rsi_peaks.append((i, rsi[i]))
            
            # RSI troughs
            if rsi[i] < rsi[i-1] and rsi[i] < rsi[i-2] and rsi[i] < rsi[i+1] and rsi[i] < rsi[i+2]:
                rsi_troughs.append((i, rsi[i]))
        
        # Check for divergences
        regular_bullish = False
        regular_bearish = False
        hidden_bullish = False
        hidden_bearish = False
        
        if len(price_peaks) >= 2 and len(rsi_peaks) >= 2:
            # Regular bearish divergence: Price makes higher high, RSI makes lower high
            if price_peaks[-1][1] > price_peaks[-2][1] and rsi_peaks[-1][1] < rsi_peaks[-2][1]:
                regular_bearish = True
            
            # Hidden bearish divergence: Price makes lower high, RSI makes higher high
            if price_peaks[-1][1] < price_peaks[-2][1] and rsi_peaks[-1][1] > rsi_peaks[-2][1]:
                hidden_bearish = True
        
        if len(price_troughs) >= 2 and len(rsi_troughs) >= 2:
            # Regular bullish divergence: Price makes lower low, RSI makes higher low
            if price_troughs[-1][1] < price_troughs[-2][1] and rsi_troughs[-1][1] > rsi_troughs[-2][1]:
                regular_bullish = True
            
            # Hidden bullish divergence: Price makes higher low, RSI makes lower low
            if price_troughs[-1][1] > price_troughs[-2][1] and rsi_troughs[-1][1] < rsi_troughs[-2][1]:
                hidden_bullish = True
        
        return {
            'regular_bullish': regular_bullish,
            'regular_bearish': regular_bearish,
            'hidden_bullish': hidden_bullish,
            'hidden_bearish': hidden_bearish
        }
    
    def calculate_volume_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate volume-based indicators (OBV and Volume Spike)
        """
        # On Balance Volume (OBV)
        df['obv'] = ta.volume.OnBalanceVolumeIndicator(df['close'], df['volume']).on_balance_volume()
        
        # Volume Moving Average
        df['volume_ma'] = df['volume'].rolling(window=20).mean()
        
        # Volume Spike (current volume > 2x average volume)
        df['volume_spike'] = df['volume'] > (df['volume_ma'] * 2)
        
        return df
    
    def calculate_all_indicators(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
        """
        Calculate all indicators and return comprehensive analysis
        """
        # Calculate basic indicators
        df = self.calculate_vortex_indicator(df)
        df = self.calculate_rsi(df)
        df = self.calculate_volume_indicators(df)
        
        # Calculate market structure
        market_structure = self.calculate_market_structure(df)
        
        # Detect RSI divergence
        rsi_divergence = self.detect_rsi_divergence(df)
        
        return df, {**market_structure, **rsi_divergence} 