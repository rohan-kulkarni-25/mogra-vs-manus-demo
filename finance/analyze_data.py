#!/usr/bin/env python3
"""
Analyze Tesla stock data - calculate trends, moving averages, and generate insights
"""
import json
import sys
from datetime import datetime

try:
    import pandas as pd
    import numpy as np
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas", "numpy", "-q"])
    import pandas as pd
    import numpy as np

def calculate_moving_averages(df):
    """Calculate various moving averages"""
    df['MA_10'] = df['close'].rolling(window=10).mean()
    df['MA_20'] = df['close'].rolling(window=20).mean()
    df['MA_50'] = df['close'].rolling(window=50).mean()
    df['MA_200'] = df['close'].rolling(window=200).mean()
    return df

def calculate_rsi(df, period=14):
    """Calculate Relative Strength Index"""
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

def calculate_volatility(df, window=20):
    """Calculate rolling volatility"""
    returns = df['close'].pct_change()
    volatility = returns.rolling(window=window).std() * np.sqrt(252) * 100  # Annualized
    return volatility

def analyze_trend(df):
    """Analyze price trend"""
    recent_prices = df['close'].tail(30)
    
    # Linear regression for trend
    x = np.arange(len(recent_prices))
    z = np.polyfit(x, recent_prices, 1)
    slope = z[0]
    
    # Determine trend
    if slope > 1:
        trend = "Strong Uptrend"
        trend_direction = "bullish"
    elif slope > 0:
        trend = "Uptrend"
        trend_direction = "bullish"
    elif slope > -1:
        trend = "Downtrend"
        trend_direction = "bearish"
    else:
        trend = "Strong Downtrend"
        trend_direction = "bearish"
    
    return trend, trend_direction, slope

def generate_insights(data, df, analysis):
    """Generate key insights"""
    insights = []
    
    current_price = data['current_price']
    prev_close = data['previous_close']
    
    # Price change
    price_change = current_price - prev_close
    price_change_pct = (price_change / prev_close) * 100
    
    if price_change > 0:
        insights.append(f"📈 Stock is up ${price_change:.2f} ({price_change_pct:.2f}%) from previous close")
    else:
        insights.append(f"📉 Stock is down ${abs(price_change):.2f} ({abs(price_change_pct):.2f}%) from previous close")
    
    # 52-week range
    high_52 = data['fifty_two_week_high']
    low_52 = data['fifty_two_week_low']
    range_position = ((current_price - low_52) / (high_52 - low_52)) * 100
    insights.append(f"📊 Trading at {range_position:.1f}% of 52-week range (${low_52:.2f} - ${high_52:.2f})")
    
    # Moving average signals
    ma_20 = analysis['ma_20_current']
    ma_50 = analysis['ma_50_current']
    
    if current_price > ma_20 and current_price > ma_50:
        insights.append("💪 Price above both 20-day and 50-day moving averages (bullish signal)")
    elif current_price < ma_20 and current_price < ma_50:
        insights.append("⚠️ Price below both 20-day and 50-day moving averages (bearish signal)")
    
    # Trend
    insights.append(f"📈 30-day trend: {analysis['trend']} (slope: {analysis['trend_slope']:.2f})")
    
    # RSI
    rsi = analysis['rsi_current']
    if rsi > 70:
        insights.append(f"🔴 RSI at {rsi:.1f} - Stock may be overbought")
    elif rsi < 30:
        insights.append(f"🟢 RSI at {rsi:.1f} - Stock may be oversold")
    else:
        insights.append(f"⚪ RSI at {rsi:.1f} - Neutral territory")
    
    # Volatility
    vol = analysis['volatility_current']
    insights.append(f"📊 Current volatility: {vol:.1f}% (annualized)")
    
    # Volume
    vol_ratio = data['volume'] / data['avg_volume']
    if vol_ratio > 1.5:
        insights.append(f"🔊 High volume day - {vol_ratio:.1f}x average volume")
    elif vol_ratio < 0.5:
        insights.append(f"🔉 Low volume day - {vol_ratio:.1f}x average volume")
    
    return insights

def analyze_tesla_data():
    """Main analysis function"""
    print("Analyzing Tesla stock data...")
    
    # Load data
    with open('manus-test/finance/tsla_data.json', 'r') as f:
        data = json.load(f)
    
    # Create DataFrame
    df = pd.DataFrame(data['historical_data'])
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    
    # Calculate indicators
    df = calculate_moving_averages(df)
    df['RSI'] = calculate_rsi(df)
    df['Volatility'] = calculate_volatility(df)
    
    # Analyze trend
    trend, trend_direction, slope = analyze_trend(df)
    
    # Prepare analysis results
    analysis = {
        'trend': trend,
        'trend_direction': trend_direction,
        'trend_slope': float(slope),
        'ma_10_current': float(df['MA_10'].iloc[-1]) if not pd.isna(df['MA_10'].iloc[-1]) else None,
        'ma_20_current': float(df['MA_20'].iloc[-1]) if not pd.isna(df['MA_20'].iloc[-1]) else None,
        'ma_50_current': float(df['MA_50'].iloc[-1]) if not pd.isna(df['MA_50'].iloc[-1]) else None,
        'ma_200_current': float(df['MA_200'].iloc[-1]) if not pd.isna(df['MA_200'].iloc[-1]) else None,
        'rsi_current': float(df['RSI'].iloc[-1]) if not pd.isna(df['RSI'].iloc[-1]) else None,
        'volatility_current': float(df['Volatility'].iloc[-1]) if not pd.isna(df['Volatility'].iloc[-1]) else None,
        'price_change_30d': float(((df['close'].iloc[-1] - df['close'].iloc[-30]) / df['close'].iloc[-30] * 100)),
        'price_change_90d': float(((df['close'].iloc[-1] - df['close'].iloc[-90]) / df['close'].iloc[-90] * 100)),
    }
    
    # Generate insights
    insights = generate_insights(data, df, analysis)
    analysis['insights'] = insights
    
    # Add moving averages to historical data
    historical_with_ma = []
    for idx, row in df.iterrows():
        historical_with_ma.append({
            'date': row['date'].strftime('%Y-%m-%d'),
            'close': float(row['close']),
            'ma_10': float(row['MA_10']) if not pd.isna(row['MA_10']) else None,
            'ma_20': float(row['MA_20']) if not pd.isna(row['MA_20']) else None,
            'ma_50': float(row['MA_50']) if not pd.isna(row['MA_50']) else None,
            'ma_200': float(row['MA_200']) if not pd.isna(row['MA_200']) else None,
            'rsi': float(row['RSI']) if not pd.isna(row['RSI']) else None,
            'volatility': float(row['Volatility']) if not pd.isna(row['Volatility']) else None,
        })
    
    # Save analysis results
    results = {
        'analysis': analysis,
        'historical_with_indicators': historical_with_ma
    }
    
    with open('manus-test/finance/tsla_analysis.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"✓ Analysis completed!")
    print(f"\nKey Metrics:")
    print(f"  Trend: {trend}")
    print(f"  20-day MA: ${analysis['ma_20_current']:.2f}")
    print(f"  50-day MA: ${analysis['ma_50_current']:.2f}")
    print(f"  RSI: {analysis['rsi_current']:.1f}")
    print(f"  30-day change: {analysis['price_change_30d']:.2f}%")
    print(f"\nInsights:")
    for insight in insights:
        print(f"  {insight}")
    
    return results

if __name__ == '__main__':
    analyze_tesla_data()
