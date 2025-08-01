import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
from datetime import datetime
import pytz
from binance_client import BinanceClient
from indicators import TechnicalIndicators
from strategy_analyzer import StrategyAnalyzer
from config import TRADING_PAIRS, TIMEFRAMES, TIMEZONE

# Page configuration
st.set_page_config(
    page_title="Binance Trading Bot - 3-Indicator Combo Strategy",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize components
@st.cache_resource
def initialize_components():
    return BinanceClient(), TechnicalIndicators(), StrategyAnalyzer()

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .confidence-bar {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 10px;
        margin: 10px 0;
    }
    .signal-item {
        background-color: #e8f4fd;
        border-left: 4px solid #1f77b4;
        padding: 8px;
        margin: 5px 0;
        border-radius: 4px;
    }
    .price-display {
        font-size: 2rem;
        font-weight: bold;
        text-align: center;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .long-bias {
        background-color: #d4edda;
        border: 2px solid #28a745;
    }
    .short-bias {
        background-color: #f8d7da;
        border: 2px solid #dc3545;
    }
    .neutral-bias {
        background-color: #fff3cd;
        border: 2px solid #ffc107;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Initialize components
    binance_client, indicators, analyzer = initialize_components()
    
    # Header
    st.markdown('<h1 class="main-header">🔥 3-Indicator Combo Strategy Bot</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: center; color: #666;">Real-time Binance Futures Analysis</h3>', unsafe_allow_html=True)
    
    # Sidebar for controls
    st.sidebar.header("🎛️ Bot Controls")
    
    # Coin selection
    selected_coin = st.sidebar.selectbox(
        "Select Trading Pair:",
        TRADING_PAIRS,
        index=0
    )
    
    # Timeframe selection
    selected_timeframe = st.sidebar.selectbox(
        "Select Timeframe:",
        list(TIMEFRAMES.keys()),
        index=2  # Default to 15min
    )
    
    # Auto-refresh toggle
    auto_refresh = st.sidebar.checkbox("🔄 Auto Refresh (30s)", value=True)
    
    # Manual refresh button
    if st.sidebar.button("🔄 Manual Refresh"):
        st.rerun()
    
    # Connection status
    st.sidebar.header("🔗 Connection Status")
    if binance_client.test_connection():
        st.sidebar.success("✅ Connected to Binance")
    else:
        st.sidebar.error("❌ Binance connection failed")
        st.sidebar.info("Please check your API keys in .env file")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📊 Real-time Analysis")
        
        # Get market data
        df = binance_client.get_klines(selected_coin, TIMEFRAMES[selected_timeframe], 100)
        
        if df is not None and len(df) > 0:
            # Calculate indicators
            df, market_analysis = indicators.calculate_all_indicators(df)
            
            # Analyze strategy
            analysis = analyzer.analyze_strategy(df, market_analysis)
            
            # Current price display
            current_price = analysis['current_price']
            price_change = analysis['price_change']
            
            # Price display with bias styling
            bias_class = ""
            if analysis['overall_bias'] == 'LONG':
                bias_class = "long-bias"
            elif analysis['overall_bias'] == 'SHORT':
                bias_class = "short-bias"
            else:
                bias_class = "neutral-bias"
            
            price_color = "green" if price_change >= 0 else "red"
            price_arrow = "↗️" if price_change >= 0 else "↘️"
            
            st.markdown(f"""
            <div class="price-display {bias_class}">
                <div style="font-size: 1.5rem; color: #666;">{selected_coin}</div>
                <div style="color: {price_color}; font-size: 3rem;">${current_price:,.2f}</div>
                <div style="color: {price_color}; font-size: 1.2rem;">
                    {price_arrow} {price_change:+.2f}%
                </div>
                <div style="font-size: 1rem; color: #666;">
                    {analysis['bias_emoji']} {analysis['overall_bias']} BIAS
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Confidence bars
            st.subheader("🎯 Trading Confidence")
            
            col_long, col_short = st.columns(2)
            
            with col_long:
                st.markdown(f"### 📈 LONG Position")
                long_score = analysis['long_score']
                long_confidence = analysis['long_confidence']
                long_emoji = analysis['long_emoji']
                
                # Progress bar for long confidence
                st.progress(min(long_score / 100, 1.0))
                st.markdown(f"**Score:** {long_score}/100 {long_emoji}")
                st.markdown(f"**Confidence:** {long_confidence}")
            
            with col_short:
                st.markdown(f"### 📉 SHORT Position")
                short_score = analysis['short_score']
                short_confidence = analysis['short_confidence']
                short_emoji = analysis['short_emoji']
                
                # Progress bar for short confidence
                st.progress(min(short_score / 100, 1.0))
                st.markdown(f"**Score:** {short_score}/100 {short_emoji}")
                st.markdown(f"**Confidence:** {short_confidence}")
            
            # Market structure analysis
            st.subheader("🏗️ Market Structure Analysis")
            market_structure = analysis['market_structure']
            
            col_ms1, col_ms2, col_ms3 = st.columns(3)
            
            with col_ms1:
                st.metric("Trend", market_structure['trend'].upper())
            
            with col_ms2:
                bos_status = "✅" if market_structure['bos_bullish'] or market_structure['bos_bearish'] else "❌"
                st.metric("BOS Detected", bos_status)
            
            with col_ms3:
                choch_status = "✅" if market_structure['choch_bullish'] or market_structure['choch_bearish'] else "❌"
                st.metric("CHoCH Detected", choch_status)
            
            # Active signals
            if analysis['signals']:
                st.subheader("🚨 Active Signals")
                for signal in analysis['signals']:
                    st.markdown(f'<div class="signal-item">• {signal}</div>', unsafe_allow_html=True)
    
    with col2:
        st.header("📈 Price Chart")
        
        if df is not None and len(df) > 0:
            # Create candlestick chart
            fig = make_subplots(
                rows=3, cols=1,
                shared_xaxes=True,
                vertical_spacing=0.05,
                subplot_titles=('Price', 'RSI', 'Vortex Indicator'),
                row_heights=[0.6, 0.2, 0.2]
            )
            
            # Candlestick chart
            fig.add_trace(
                go.Candlestick(
                    x=df.index,
                    open=df['open'],
                    high=df['high'],
                    low=df['low'],
                    close=df['close'],
                    name='Price'
                ),
                row=1, col=1
            )
            
            # RSI
            if 'rsi' in df.columns:
                fig.add_trace(
                    go.Scatter(
                        x=df.index,
                        y=df['rsi'],
                        name='RSI',
                        line=dict(color='purple')
                    ),
                    row=2, col=1
                )
                
                # RSI overbought/oversold lines
                fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
                fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)
                fig.add_hline(y=50, line_dash="dot", line_color="gray", row=2, col=1)
            
            # Vortex Indicator
            if 'vi_plus' in df.columns and 'vi_minus' in df.columns:
                fig.add_trace(
                    go.Scatter(
                        x=df.index,
                        y=df['vi_plus'],
                        name='VI+',
                        line=dict(color='green')
                    ),
                    row=3, col=1
                )
                
                fig.add_trace(
                    go.Scatter(
                        x=df.index,
                        y=df['vi_minus'],
                        name='VI-',
                        line=dict(color='red')
                    ),
                    row=3, col=1
                )
            
            fig.update_layout(
                height=600,
                showlegend=True,
                xaxis_rangeslider_visible=False
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    # Latest 10 candles table
    st.header("📋 Latest 10 Candles")
    
    if df is not None and len(df) > 0:
        # Prepare table data
        table_df = df.tail(10).copy()
        table_df.reset_index(inplace=True)
        table_df['timestamp'] = table_df['timestamp'].dt.strftime('%H:%M:%S')
        
        # Format numbers
        for col in ['open', 'high', 'low', 'close']:
            table_df[col] = table_df[col].round(4)
        
        # Add indicator values
        if 'rsi' in table_df.columns:
            table_df['RSI'] = table_df['rsi'].round(2)
        if 'vi_plus' in table_df.columns:
            table_df['VI+'] = table_df['vi_plus'].round(3)
        if 'vi_minus' in table_df.columns:
            table_df['VI-'] = table_df['vi_minus'].round(3)
        
        # Color coding for indicators
        def color_rsi(val):
            if pd.isna(val):
                return ''
            if val > 70:
                return 'background-color: #ffcccc'
            elif val < 30:
                return 'background-color: #ccffcc'
            else:
                return ''
        
        def color_vi(val, vi_type):
            if pd.isna(val):
                return ''
            if vi_type == 'plus' and val > 1.1:
                return 'background-color: #ccffcc'
            elif vi_type == 'minus' and val > 1.1:
                return 'background-color: #ffcccc'
            else:
                return ''
        
        # Apply styling
        styled_df = table_df.style.applymap(color_rsi, subset=['RSI'])
        
        # Display table
        st.dataframe(styled_df, use_container_width=True)
    
    # Footer with timestamp
    st.markdown("---")
    karachi_tz = pytz.timezone(TIMEZONE)
    current_time = datetime.now(karachi_tz).strftime("%Y-%m-%d %H:%M:%S PKT")
    st.markdown(f"<p style='text-align: center; color: #666;'>Last updated: {current_time}</p>", unsafe_allow_html=True)
    
    # Auto-refresh logic
    if auto_refresh:
        time.sleep(30)
        st.rerun()

if __name__ == "__main__":
    main() 