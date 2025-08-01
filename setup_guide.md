# 🚀 Complete Setup Guide - Binance Trading Bot

## Prerequisites

Before starting, make sure you have:
- Python 3.8 or higher installed
- A Binance account
- Basic knowledge of cryptocurrency trading

## Step 1: Get Binance API Keys

1. **Go to Binance**: Visit [https://www.binance.com](https://www.binance.com)
2. **Login**: Sign in to your account
3. **API Management**: Go to Profile → API Management
4. **Create API Key**: Click "Create API"
5. **Set Permissions**: 
   - ✅ Enable "Read Info" (required)
   - ❌ Disable "Enable Trading" (for safety)
   - ❌ Disable "Enable Futures" (for safety)
   - ❌ Disable "Enable Withdrawals" (for safety)
6. **Save Keys**: Copy your API Key and Secret Key

## Step 2: Install Python Dependencies

Open your terminal/command prompt and run:

```bash
# Navigate to the bot directory
cd binance_bot

# Install all required packages
pip install -r requirements.txt
```

If you get any errors, try:
```bash
# Upgrade pip first
pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt
```

## Step 3: Configure API Keys

1. **Create .env file**:
```bash
# Copy the example file
cp env_example.txt .env
```

2. **Edit .env file**:
Open the `.env` file in any text editor and replace:
```
BINANCE_API_KEY=your_binance_api_key_here
BINANCE_SECRET_KEY=your_binance_secret_key_here
```

With your actual API keys:
```
BINANCE_API_KEY=abc123def456ghi789
BINANCE_SECRET_KEY=xyz789uvw456rst123
```

## Step 4: Test the Bot

1. **Run the application**:
```bash
streamlit run app.py
```

2. **Check connection**:
- The bot will open in your web browser
- Look for "✅ Connected to Binance" in the sidebar
- If you see "❌ Binance connection failed", check your API keys

## Step 5: Using the Bot

### Basic Navigation
1. **Select Trading Pair**: Choose from BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT
2. **Select Timeframe**: Choose 5min, 10min, 15min, or 30min
3. **Enable Auto-refresh**: Check the box for real-time updates

### Understanding the Interface

#### Price Display
- **Current Price**: Live price with color coding (green = up, red = down)
- **Price Change**: Percentage change from previous candle
- **Bias Indicator**: Shows LONG/SHORT/NEUTRAL bias

#### Confidence Bars
- **Long Position**: Green progress bar showing confidence for buying
- **Short Position**: Red progress bar showing confidence for selling
- **Score**: 0-100 scale (higher = more confident)

#### Market Structure
- **Trend**: Current market trend (bullish/bearish/sideways)
- **BOS**: Break of Structure detected
- **CHoCH**: Change of Character detected

#### Active Signals
- List of all current trading signals
- Each signal explains what indicator triggered it

#### Charts
- **Candlestick Chart**: Price action with OHLC data
- **RSI Chart**: Relative Strength Index (purple line)
- **Vortex Chart**: VI+ (green) and VI- (red) lines

#### Data Table
- Latest 10 candles with all indicator values
- Color coding for easy interpretation

## Troubleshooting

### Common Issues

1. **"Binance connection failed"**
   - Check your API keys in .env file
   - Make sure keys are correct and have read permissions
   - Verify internet connection

2. **"Module not found" errors**
   - Run `pip install -r requirements.txt` again
   - Make sure you're in the correct directory

3. **Charts not loading**
   - Check internet connection
   - Try refreshing the page
   - Check if Binance API is accessible

4. **Slow performance**
   - Reduce auto-refresh frequency
   - Close other applications
   - Check your internet speed

### Error Messages

- **"API key format invalid"**: Check your API key format
- **"Signature for this request is not valid"**: Check your secret key
- **"IP address not allowed"**: Add your IP to Binance API whitelist

## Advanced Configuration

### Customizing Indicators

Edit `config.py` to modify:
```python
# Indicator settings
INDICATOR_SETTINGS = {
    'rsi_period': 14,        # RSI period
    'rsi_overbought': 70,    # RSI overbought level
    'rsi_oversold': 30,      # RSI oversold level
    'vortex_period': 20,     # Vortex indicator period
    'volume_ma_period': 20   # Volume moving average period
}
```

### Adding New Trading Pairs

Edit `config.py`:
```python
TRADING_PAIRS = [
    'BTCUSDT',
    'ETHUSDT', 
    'SOLUSDT',
    'XRPUSDT',
    'ADAUSDT',  # Add new pairs here
    'DOTUSDT'
]
```

### Changing Confidence Thresholds

Edit `config.py`:
```python
CONFIDENCE_THRESHOLDS = {
    'high': 80,    # High confidence level
    'medium': 60,  # Medium confidence level
    'low': 40      # Low confidence level
}
```

## Security Best Practices

1. **API Key Security**:
   - Never share your API keys
   - Use read-only permissions only
   - Regularly rotate your keys
   - Don't commit .env file to git

2. **Network Security**:
   - Use a secure internet connection
   - Consider using a VPN
   - Whitelist your IP in Binance

3. **System Security**:
   - Keep your system updated
   - Use antivirus software
   - Don't run the bot on public computers

## Performance Tips

1. **Optimal Settings**:
   - Use 15min timeframe for best results
   - Monitor during active trading hours
   - Use auto-refresh for real-time updates

2. **Resource Management**:
   - Close unnecessary applications
   - Monitor CPU and memory usage
   - Restart the bot if it becomes slow

3. **Data Management**:
   - The bot fetches last 100 candles
   - Data is automatically updated
   - No data is stored locally

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your API keys and permissions
3. Test your internet connection
4. Check Binance API status
5. Review the error messages carefully

## Disclaimer

This bot is for educational purposes only. It provides analysis and signals but does not execute trades. Always:
- Do your own research
- Never invest more than you can afford to lose
- Understand the risks of cryptocurrency trading
- Consider consulting a financial advisor 