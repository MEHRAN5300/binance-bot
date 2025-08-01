import os
from dotenv import load_dotenv

load_dotenv()

# Binance API Configuration
BINANCE_API_KEY = os.getenv('BINANCE_API_KEY', '')
BINANCE_SECRET_KEY = os.getenv('BINANCE_SECRET_KEY', '')

# Available trading pairs
TRADING_PAIRS = [
    'BTCUSDT',
    'ETHUSDT', 
    'SOLUSDT',
    'XRPUSDT'
]

# Available timeframes
TIMEFRAMES = {
    '5min': '5m',
    '10min': '10m', 
    '15min': '15m',
    '30min': '30m'
}

# Indicator settings
INDICATOR_SETTINGS = {
    'rsi_period': 14,
    'rsi_overbought': 70,
    'rsi_oversold': 30,
    'vortex_period': 20,
    'volume_ma_period': 20
}

# Karachi timezone
TIMEZONE = 'Asia/Karachi'

# Confidence thresholds
CONFIDENCE_THRESHOLDS = {
    'high': 80,
    'medium': 60,
    'low': 40
} 