#!/usr/bin/env python3
"""
Fetch Tesla (TSLA) stock data using yfinance
"""
import json
import sys
from datetime import datetime, timedelta

try:
    import yfinance as yf
except ImportError:
    print("Installing yfinance...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "yfinance", "-q"])
    import yfinance as yf

def fetch_tesla_data():
    """Fetch Tesla stock data"""
    print("Fetching Tesla (TSLA) stock data...")
    
    # Create ticker object
    tsla = yf.Ticker("TSLA")
    
    # Get historical data (1 year)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    hist = tsla.history(start=start_date, end=end_date)
    
    # Get current info
    info = tsla.info
    
    # Prepare data
    data = {
        'symbol': 'TSLA',
        'company_name': info.get('longName', 'Tesla, Inc.'),
        'current_price': info.get('currentPrice', hist['Close'].iloc[-1]),
        'previous_close': info.get('previousClose', hist['Close'].iloc[-2] if len(hist) > 1 else None),
        'open': info.get('open', hist['Open'].iloc[-1]),
        'day_high': info.get('dayHigh', hist['High'].iloc[-1]),
        'day_low': info.get('dayLow', hist['Low'].iloc[-1]),
        'volume': info.get('volume', int(hist['Volume'].iloc[-1])),
        'avg_volume': info.get('averageVolume', int(hist['Volume'].mean())),
        'market_cap': info.get('marketCap', None),
        'fifty_two_week_high': info.get('fiftyTwoWeekHigh', hist['High'].max()),
        'fifty_two_week_low': info.get('fiftyTwoWeekLow', hist['Low'].min()),
        'pe_ratio': info.get('trailingPE', None),
        'eps': info.get('trailingEps', None),
        'dividend_yield': info.get('dividendYield', None),
        'beta': info.get('beta', None),
        'timestamp': datetime.now().isoformat(),
        'historical_data': []
    }
    
    # Add historical data
    for date, row in hist.iterrows():
        data['historical_data'].append({
            'date': date.strftime('%Y-%m-%d'),
            'open': float(row['Open']),
            'high': float(row['High']),
            'low': float(row['Low']),
            'close': float(row['Close']),
            'volume': int(row['Volume'])
        })
    
    # Save to JSON
    with open('manus-test/finance/tsla_data.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"✓ Data fetched successfully!")
    print(f"  Current Price: ${data['current_price']:.2f}")
    print(f"  52-Week High: ${data['fifty_two_week_high']:.2f}")
    print(f"  52-Week Low: ${data['fifty_two_week_low']:.2f}")
    print(f"  Volume: {data['volume']:,}")
    print(f"  Historical data points: {len(data['historical_data'])}")
    
    return data

if __name__ == '__main__':
    fetch_tesla_data()
