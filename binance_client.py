from binance.client import Client
from binance.exceptions import BinanceAPIException
import pandas as pd
import time
from datetime import datetime, timedelta
import pytz
from typing import Optional, Dict, List
from config import BINANCE_API_KEY, BINANCE_SECRET_KEY, TIMEZONE

class BinanceClient:
    def __init__(self):
        """Initialize Binance client"""
        try:
            self.client = Client(BINANCE_API_KEY, BINANCE_SECRET_KEY)
            self.karachi_tz = pytz.timezone(TIMEZONE)
        except Exception as e:
            print(f"Error initializing Binance client: {e}")
            self.client = None
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """Get current price for a symbol"""
        try:
            if not self.client:
                return None
            
            ticker = self.client.get_symbol_ticker(symbol=symbol)
            return float(ticker['price'])
        except Exception as e:
            print(f"Error getting current price for {symbol}: {e}")
            return None
    
    def get_klines(self, symbol: str, interval: str, limit: int = 100) -> Optional[pd.DataFrame]:
        """
        Get kline/candlestick data from Binance
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            interval: Time interval (e.g., '5m', '15m', '1h')
            limit: Number of candles to fetch (max 1000)
        
        Returns:
            DataFrame with OHLCV data
        """
        try:
            if not self.client:
                return None
            
            klines = self.client.get_klines(
                symbol=symbol,
                interval=interval,
                limit=limit
            )
            
            # Convert to DataFrame
            df = pd.DataFrame(klines, columns=[
                'timestamp', 'open', 'high', 'low', 'close', 'volume',
                'close_time', 'quote_asset_volume', 'number_of_trades',
                'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'
            ])
            
            # Convert data types
            numeric_columns = ['open', 'high', 'low', 'close', 'volume']
            for col in numeric_columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # Convert timestamp to datetime
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            df['timestamp'] = df['timestamp'].dt.tz_localize('UTC').dt.tz_convert(self.karachi_tz)
            
            # Set timestamp as index
            df.set_index('timestamp', inplace=True)
            
            # Keep only necessary columns
            df = df[['open', 'high', 'low', 'close', 'volume']]
            
            return df
            
        except BinanceAPIException as e:
            print(f"Binance API error: {e}")
            return None
        except Exception as e:
            print(f"Error fetching klines for {symbol}: {e}")
            return None
    
    def get_24hr_ticker(self, symbol: str) -> Optional[Dict]:
        """Get 24-hour ticker statistics"""
        try:
            if not self.client:
                return None
            
            ticker = self.client.get_ticker(symbol=symbol)
            return {
                'symbol': ticker['symbol'],
                'price_change': float(ticker['priceChange']),
                'price_change_percent': float(ticker['priceChangePercent']),
                'weighted_avg_price': float(ticker['weightedAvgPrice']),
                'prev_close_price': float(ticker['prevClosePrice']),
                'last_price': float(ticker['lastPrice']),
                'bid_price': float(ticker['bidPrice']),
                'ask_price': float(ticker['askPrice']),
                'open_price': float(ticker['openPrice']),
                'high_price': float(ticker['highPrice']),
                'low_price': float(ticker['lowPrice']),
                'volume': float(ticker['volume']),
                'quote_volume': float(ticker['quoteVolume']),
                'count': int(ticker['count'])
            }
        except Exception as e:
            print(f"Error getting 24hr ticker for {symbol}: {e}")
            return None
    
    def get_server_time(self) -> Optional[datetime]:
        """Get Binance server time"""
        try:
            if not self.client:
                return None
            
            server_time = self.client.get_server_time()
            timestamp = datetime.fromtimestamp(server_time['serverTime'] / 1000)
            timestamp = pytz.utc.localize(timestamp).astimezone(self.karachi_tz)
            return timestamp
        except Exception as e:
            print(f"Error getting server time: {e}")
            return None
    
    def test_connection(self) -> bool:
        """Test if Binance API connection is working"""
        try:
            if not self.client:
                return False
            
            # Try to get server time
            server_time = self.get_server_time()
            return server_time is not None
        except Exception as e:
            print(f"Connection test failed: {e}")
            return False 