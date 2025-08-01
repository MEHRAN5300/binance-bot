# 🔥 3-Indicator Combo Strategy Binance Bot

A real-time cryptocurrency trading analysis bot that combines Market Structure, Vortex Indicator, and RSI with divergence detection for Binance Futures trading.

## 📊 Strategy Overview

### 1. Market Structure + Break of Structure (BOS) / CHoCH
- **Foundation**: Identifies trend direction and market structure changes
- **Long Signal**: CHoCH from bearish to bullish
- **Short Signal**: BOS in a bearish trend (new lower low)

### 2. Vortex Indicator (VI)
- **Purpose**: Measures trend strength based on volume flow and price movement
- **Settings**: Period 20 for 5-min and 15-min charts
- **Long Signal**: VI+ crosses above VI−
- **Short Signal**: VI− crosses above VI+

### 3. Relative Strength Index (RSI) – Smart Divergence Mode
- **Purpose**: Confirms strength and catches divergences
- **Settings**: RSI (14), hidden divergence detection
- **Long Signal**: Hidden bullish divergence + RSI crossing above 50
- **Short Signal**: Hidden bearish divergence + RSI crossing below 50

### 4. Volume Analysis (Bonus Filter)
- **OBV (On Balance Volume)**: Confirms real money entering trades
- **Volume Spike Detection**: Identifies unusual volume activity

## 🚀 Features

- ✅ Real-time data from Binance API
- ✅ 4 Trading Pairs: BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT
- ✅ 4 Timeframes: 5min, 10min, 15min, 30min
- ✅ Karachi timezone support
- ✅ Confidence bars for Long/Short positions
- ✅ Live price updates with bias indicators
- ✅ Interactive charts with all indicators
- ✅ Latest 10 candles table with color coding
- ✅ Auto-refresh every 30 seconds
- ✅ Beautiful modern UI

## 📋 Requirements

- Python 3.8+
- Binance API keys (read-only permissions)
- Internet connection

## 🛠️ Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd binance_bot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up API keys**
```bash
# Copy the example file
cp env_example.txt .env

# Edit .env file with your Binance API keys
# Get your keys from: https://www.binance.com/en/my/settings/api-management
```

4. **Run the bot**
```bash
streamlit run app.py
```

## 🎯 How to Use

1. **Start the application**: Run `streamlit run app.py`
2. **Select Trading Pair**: Choose from BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT
3. **Select Timeframe**: Choose 5min, 10min, 15min, or 30min
4. **Monitor Confidence**: Watch the confidence bars for Long/Short positions
5. **Check Signals**: Review active signals in the signals section
6. **Auto-refresh**: Enable auto-refresh for real-time updates

## 📈 Understanding the Analysis

### Confidence Levels
- **High (80-100)**: Strong signal, consider taking position
- **Medium (60-79)**: Moderate signal, wait for confirmation
- **Low (40-59)**: Weak signal, avoid trading
- **Very Low (0-39)**: No clear direction

### Market Structure
- **Bullish Trend**: Higher highs and higher lows
- **Bearish Trend**: Lower highs and lower lows
- **BOS**: Break of Structure - continuation of trend
- **CHoCH**: Change of Character - trend reversal

### Indicator Signals
- **RSI**: Above 70 = overbought, below 30 = oversold
- **Vortex**: VI+ > VI- = bullish, VI- > VI+ = bearish
- **Volume**: Spikes indicate strong moves

## 🔧 Configuration

Edit `config.py` to customize:
- Trading pairs
- Timeframes
- Indicator settings
- Confidence thresholds

## 📱 Screenshots

The bot features:
- Real-time price display with bias indicators
- Confidence bars for Long/Short positions
- Interactive candlestick charts with RSI and Vortex indicators
- Latest 10 candles table with color coding
- Active signals display
- Market structure analysis

## ⚠️ Disclaimer

This bot is for educational and analysis purposes only. It does not execute actual trades. Always do your own research and never invest more than you can afford to lose.

---

# 🔥 3-Indicator Combo Strategy Binance Bot (Roman Urdu Guide)

## 📊 Strategy ka Overview

### 1. Market Structure + Break of Structure (BOS) / CHoCH
- **Foundation**: Trend direction aur market structure changes identify karta hai
- **Long Signal**: Bearish se bullish CHoCH
- **Short Signal**: Bearish trend mein BOS (new lower low)

### 2. Vortex Indicator (VI)
- **Purpose**: Volume flow aur price movement ke basis par trend strength measure karta hai
- **Settings**: 5-min aur 15-min charts ke liye Period 20
- **Long Signal**: VI+ VI− ke upar cross kare
- **Short Signal**: VI− VI+ ke upar cross kare

### 3. Relative Strength Index (RSI) – Smart Divergence Mode
- **Purpose**: Strength confirm karta hai aur divergences catch karta hai
- **Settings**: RSI (14), hidden divergence detection
- **Long Signal**: Hidden bullish divergence + RSI 50 ke upar cross kare
- **Short Signal**: Hidden bearish divergence + RSI 50 ke neeche cross kare

### 4. Volume Analysis (Bonus Filter)
- **OBV (On Balance Volume)**: Real money entry confirm karta hai
- **Volume Spike Detection**: Unusual volume activity identify karta hai

## 🚀 Features

- ✅ Binance API se real-time data
- ✅ 4 Trading Pairs: BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT
- ✅ 4 Timeframes: 5min, 10min, 15min, 30min
- ✅ Karachi timezone support
- ✅ Long/Short positions ke liye confidence bars
- ✅ Live price updates with bias indicators
- ✅ Interactive charts with all indicators
- ✅ Latest 10 candles table with color coding
- ✅ Har 30 seconds mein auto-refresh
- ✅ Beautiful modern UI

## 📋 Requirements

- Python 3.8+
- Binance API keys (read-only permissions)
- Internet connection

## 🛠️ Installation

1. **Repository clone karein**
```bash
git clone <repository-url>
cd binance_bot
```

2. **Dependencies install karein**
```bash
pip install -r requirements.txt
```

3. **API keys set up karein**
```bash
# Example file copy karein
cp env_example.txt .env

# .env file mein apne Binance API keys add karein
# Keys yahan se lein: https://www.binance.com/en/my/settings/api-management
```

4. **Bot run karein**
```bash
streamlit run app.py
```

## 🎯 Kaise Use Karein

1. **Application start karein**: `streamlit run app.py` run karein
2. **Trading Pair select karein**: BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT mein se choose karein
3. **Timeframe select karein**: 5min, 10min, 15min, ya 30min choose karein
4. **Confidence monitor karein**: Long/Short positions ke confidence bars dekhein
5. **Signals check karein**: Active signals section mein review karein
6. **Auto-refresh**: Real-time updates ke liye auto-refresh enable karein

## 📈 Analysis Samajhne ke Liye

### Confidence Levels
- **High (80-100)**: Strong signal, position lene ka sochein
- **Medium (60-79)**: Moderate signal, confirmation ka wait karein
- **Low (40-59)**: Weak signal, trading avoid karein
- **Very Low (0-39)**: Koi clear direction nahi

### Market Structure
- **Bullish Trend**: Higher highs aur higher lows
- **Bearish Trend**: Lower highs aur lower lows
- **BOS**: Break of Structure - trend continuation
- **CHoCH**: Change of Character - trend reversal

### Indicator Signals
- **RSI**: 70 ke upar = overbought, 30 ke neeche = oversold
- **Vortex**: VI+ > VI- = bullish, VI- > VI+ = bearish
- **Volume**: Spikes strong moves indicate karte hain

## 🔧 Configuration

`config.py` edit karke customize karein:
- Trading pairs
- Timeframes
- Indicator settings
- Confidence thresholds

## ⚠️ Disclaimer

Ye bot sirf educational aur analysis purposes ke liye hai. Ye actual trades execute nahi karta. Hamesha apna research karein aur kabhi bhi apne afford se zyada invest na karein. 