#!/usr/bin/env python3
"""
Test script for Binance Trading Bot
This script tests all components to ensure they work correctly
"""

import sys
import os
from datetime import datetime
import pytz

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        from config import TRADING_PAIRS, TIMEFRAMES, TIMEZONE
        print("✅ Config module imported successfully")
    except Exception as e:
        print(f"❌ Config module import failed: {e}")
        return False
    
    try:
        from binance_client import BinanceClient
        print("✅ Binance client module imported successfully")
    except Exception as e:
        print(f"❌ Binance client module import failed: {e}")
        return False
    
    try:
        from indicators import TechnicalIndicators
        print("✅ Indicators module imported successfully")
    except Exception as e:
        print(f"❌ Indicators module import failed: {e}")
        return False
    
    try:
        from strategy_analyzer import StrategyAnalyzer
        print("✅ Strategy analyzer module imported successfully")
    except Exception as e:
        print(f"❌ Strategy analyzer module import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration settings"""
    print("\n🔍 Testing configuration...")
    
    from config import TRADING_PAIRS, TIMEFRAMES, TIMEZONE
    
    print(f"✅ Trading pairs: {TRADING_PAIRS}")
    print(f"✅ Timeframes: {list(TIMEFRAMES.keys())}")
    print(f"✅ Timezone: {TIMEZONE}")
    
    # Test timezone
    try:
        karachi_tz = pytz.timezone(TIMEZONE)
        current_time = datetime.now(karachi_tz)
        print(f"✅ Timezone test: {current_time.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    except Exception as e:
        print(f"❌ Timezone test failed: {e}")
        return False
    
    return True

def test_binance_connection():
    """Test Binance API connection"""
    print("\n🔍 Testing Binance connection...")
    
    from binance_client import BinanceClient
    
    client = BinanceClient()
    
    if client.test_connection():
        print("✅ Binance connection successful")
        
        # Test getting current price
        price = client.get_current_price('BTCUSDT')
        if price:
            print(f"✅ Current BTC price: ${price:,.2f}")
        else:
            print("⚠️ Could not get current price (API keys may be missing)")
        
        return True
    else:
        print("❌ Binance connection failed")
        print("ℹ️ This is normal if API keys are not configured")
        return False

def test_indicators():
    """Test technical indicators"""
    print("\n🔍 Testing technical indicators...")
    
    import pandas as pd
    import numpy as np
    from indicators import TechnicalIndicators
    
    # Create sample data
    dates = pd.date_range('2024-01-01', periods=100, freq='5min')
    np.random.seed(42)
    
    sample_data = pd.DataFrame({
        'open': np.random.uniform(45000, 50000, 100),
        'high': np.random.uniform(45000, 50000, 100),
        'low': np.random.uniform(45000, 50000, 100),
        'close': np.random.uniform(45000, 50000, 100),
        'volume': np.random.uniform(1000, 5000, 100)
    }, index=dates)
    
    # Ensure high >= open,close and low <= open,close
    sample_data['high'] = sample_data[['open', 'close']].max(axis=1) + np.random.uniform(0, 100, 100)
    sample_data['low'] = sample_data[['open', 'close']].min(axis=1) - np.random.uniform(0, 100, 100)
    
    indicators = TechnicalIndicators()
    
    try:
        # Test all indicators
        df, analysis = indicators.calculate_all_indicators(sample_data)
        print("✅ All indicators calculated successfully")
        
        # Check if all expected columns exist
        expected_columns = ['rsi', 'vi_plus', 'vi_minus', 'obv', 'volume_ma', 'volume_spike']
        missing_columns = [col for col in expected_columns if col not in df.columns]
        
        if missing_columns:
            print(f"⚠️ Missing columns: {missing_columns}")
        else:
            print("✅ All indicator columns present")
        
        # Test market structure analysis
        if 'trend' in analysis:
            print(f"✅ Market structure analysis: {analysis['trend']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Indicators test failed: {e}")
        return False

def test_strategy_analyzer():
    """Test strategy analyzer"""
    print("\n🔍 Testing strategy analyzer...")
    
    import pandas as pd
    import numpy as np
    from indicators import TechnicalIndicators
    from strategy_analyzer import StrategyAnalyzer
    
    # Create sample data
    dates = pd.date_range('2024-01-01', periods=100, freq='5min')
    np.random.seed(42)
    
    sample_data = pd.DataFrame({
        'open': np.random.uniform(45000, 50000, 100),
        'high': np.random.uniform(45000, 50000, 100),
        'low': np.random.uniform(45000, 50000, 100),
        'close': np.random.uniform(45000, 50000, 100),
        'volume': np.random.uniform(1000, 5000, 100)
    }, index=dates)
    
    # Ensure high >= open,close and low <= open,close
    sample_data['high'] = sample_data[['open', 'close']].max(axis=1) + np.random.uniform(0, 100, 100)
    sample_data['low'] = sample_data[['open', 'close']].min(axis=1) - np.random.uniform(0, 100, 100)
    
    indicators = TechnicalIndicators()
    analyzer = StrategyAnalyzer()
    
    try:
        # Calculate indicators
        df, market_analysis = indicators.calculate_all_indicators(sample_data)
        
        # Analyze strategy
        analysis = analyzer.analyze_strategy(df, market_analysis)
        
        print("✅ Strategy analysis completed successfully")
        print(f"✅ Long score: {analysis['long_score']}")
        print(f"✅ Short score: {analysis['short_score']}")
        print(f"✅ Overall bias: {analysis['overall_bias']}")
        print(f"✅ Number of signals: {len(analysis['signals'])}")
        
        return True
        
    except Exception as e:
        print(f"❌ Strategy analyzer test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Binance Trading Bot Tests")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config,
        test_binance_connection,
        test_indicators,
        test_strategy_analyzer
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The bot is ready to use.")
        print("\n📝 Next steps:")
        print("1. Set up your Binance API keys in .env file")
        print("2. Run: streamlit run app.py")
        print("3. Open the web interface in your browser")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check if Python version is 3.8 or higher")
        print("3. Verify all files are in the correct directory")

if __name__ == "__main__":
    main() 