#!/usr/bin/env python3
"""
Generate visualizations for Tesla stock analysis
"""
import json
import sys

try:
    import matplotlib
    matplotlib.use('Agg')  # Non-interactive backend
    import matplotlib.pyplot as plt
    import pandas as pd
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "matplotlib", "pandas", "-q"])
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import pandas as pd

# Set style
plt.style.use('dark_background')

def create_price_chart():
    """Create main price chart with moving averages"""
    print("Creating price chart...")
    
    # Load data
    with open('manus-test/finance/tsla_data.json', 'r') as f:
        data = json.load(f)
    
    with open('manus-test/finance/tsla_analysis.json', 'r') as f:
        analysis = json.load(f)
    
    # Create DataFrame
    df = pd.DataFrame(analysis['historical_with_indicators'])
    df['date'] = pd.to_datetime(df['date'])
    
    # Create figure
    fig, ax = plt.subplots(figsize=(14, 7))
    
    # Plot price and moving averages
    ax.plot(df['date'], df['close'], label='Close Price', linewidth=2, color='#00D9FF')
    ax.plot(df['date'], df['ma_20'], label='20-day MA', linewidth=1.5, color='#FFA500', alpha=0.8)
    ax.plot(df['date'], df['ma_50'], label='50-day MA', linewidth=1.5, color='#00FF00', alpha=0.8)
    ax.plot(df['date'], df['ma_200'], label='200-day MA', linewidth=1.5, color='#FF1493', alpha=0.8)
    
    ax.set_title(f"Tesla (TSLA) Stock Price - Last 12 Months", fontsize=18, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Price ($)', fontsize=12)
    ax.legend(loc='best', fontsize=10)
    ax.grid(True, alpha=0.3)
    
    # Format x-axis
    fig.autofmt_xdate()
    
    plt.tight_layout()
    plt.savefig('manus-test/finance/price_chart.png', dpi=150, bbox_inches='tight', facecolor='#1a1a1a')
    plt.close()
    
    print("✓ Price chart saved")

def create_volume_chart():
    """Create volume chart"""
    print("Creating volume chart...")
    
    with open('manus-test/finance/tsla_data.json', 'r') as f:
        data = json.load(f)
    
    df = pd.DataFrame(data['historical_data'])
    df['date'] = pd.to_datetime(df['date'])
    
    fig, ax = plt.subplots(figsize=(14, 4))
    
    # Color bars based on price change
    colors = ['#00FF00' if df['close'].iloc[i] >= df['open'].iloc[i] else '#FF0000' 
              for i in range(len(df))]
    
    ax.bar(df['date'], df['volume'], color=colors, alpha=0.6)
    ax.set_title('Trading Volume', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Date', fontsize=10)
    ax.set_ylabel('Volume', fontsize=10)
    ax.grid(True, alpha=0.3, axis='y')
    
    # Format y-axis
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e6:.1f}M'))
    
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.savefig('manus-test/finance/volume_chart.png', dpi=150, bbox_inches='tight', facecolor='#1a1a1a')
    plt.close()
    
    print("✓ Volume chart saved")

def create_rsi_chart():
    """Create RSI indicator chart"""
    print("Creating RSI chart...")
    
    with open('manus-test/finance/tsla_analysis.json', 'r') as f:
        analysis = json.load(f)
    
    df = pd.DataFrame(analysis['historical_with_indicators'])
    df['date'] = pd.to_datetime(df['date'])
    df = df[df['rsi'].notna()]
    
    fig, ax = plt.subplots(figsize=(14, 4))
    
    ax.plot(df['date'], df['rsi'], linewidth=2, color='#9370DB')
    ax.axhline(y=70, color='#FF0000', linestyle='--', linewidth=1, alpha=0.7, label='Overbought (70)')
    ax.axhline(y=30, color='#00FF00', linestyle='--', linewidth=1, alpha=0.7, label='Oversold (30)')
    ax.fill_between(df['date'], 30, 70, alpha=0.1, color='gray')
    
    ax.set_title('Relative Strength Index (RSI)', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Date', fontsize=10)
    ax.set_ylabel('RSI', fontsize=10)
    ax.set_ylim(0, 100)
    ax.legend(loc='best', fontsize=9)
    ax.grid(True, alpha=0.3)
    
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.savefig('manus-test/finance/rsi_chart.png', dpi=150, bbox_inches='tight', facecolor='#1a1a1a')
    plt.close()
    
    print("✓ RSI chart saved")

def create_volatility_chart():
    """Create volatility chart"""
    print("Creating volatility chart...")
    
    with open('manus-test/finance/tsla_analysis.json', 'r') as f:
        analysis = json.load(f)
    
    df = pd.DataFrame(analysis['historical_with_indicators'])
    df['date'] = pd.to_datetime(df['date'])
    df = df[df['volatility'].notna()]
    
    fig, ax = plt.subplots(figsize=(14, 4))
    
    ax.plot(df['date'], df['volatility'], linewidth=2, color='#FFD700')
    ax.fill_between(df['date'], df['volatility'], alpha=0.3, color='#FFD700')
    
    ax.set_title('Rolling Volatility (20-day, Annualized)', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Date', fontsize=10)
    ax.set_ylabel('Volatility (%)', fontsize=10)
    ax.grid(True, alpha=0.3)
    
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.savefig('manus-test/finance/volatility_chart.png', dpi=150, bbox_inches='tight', facecolor='#1a1a1a')
    plt.close()
    
    print("✓ Volatility chart saved")

def generate_all_charts():
    """Generate all charts"""
    create_price_chart()
    create_volume_chart()
    create_rsi_chart()
    create_volatility_chart()
    print("\n✓ All charts generated successfully!")

if __name__ == '__main__':
    generate_all_charts()
