#!/usr/bin/env python3
"""
Create HTML dashboard for Tesla stock analysis
"""
import json
import base64
from datetime import datetime

def encode_image(image_path):
    """Encode image to base64 for embedding"""
    try:
        with open(image_path, 'rb') as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return None

def format_number(num, prefix='$', decimals=2):
    """Format number with prefix and decimals"""
    if num is None:
        return 'N/A'
    if abs(num) >= 1e9:
        return f"{prefix}{num/1e9:.{decimals}f}B"
    elif abs(num) >= 1e6:
        return f"{prefix}{num/1e6:.{decimals}f}M"
    elif abs(num) >= 1e3:
        return f"{prefix}{num/1e3:.{decimals}f}K"
    else:
        return f"{prefix}{num:.{decimals}f}"

def create_dashboard():
    """Create the HTML dashboard"""
    print("Creating dashboard...")
    
    # Load data
    with open('manus-test/finance/tsla_data.json', 'r') as f:
        data = json.load(f)
    
    with open('manus-test/finance/tsla_analysis.json', 'r') as f:
        analysis_data = json.load(f)
    
    analysis = analysis_data['analysis']
    
    # Encode images
    price_chart = encode_image('manus-test/finance/price_chart.png')
    volume_chart = encode_image('manus-test/finance/volume_chart.png')
    rsi_chart = encode_image('manus-test/finance/rsi_chart.png')
    volatility_chart = encode_image('manus-test/finance/volatility_chart.png')
    
    # Calculate price change
    price_change = data['current_price'] - data['previous_close']
    price_change_pct = (price_change / data['previous_close']) * 100
    change_color = '#00FF00' if price_change >= 0 else '#FF0000'
    change_symbol = '▲' if price_change >= 0 else '▼'
    
    # Generate HTML
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tesla (TSLA) Stock Analysis Dashboard</title>
</head>
<body>
    <h1>Tesla Stock Dashboard</h1>
    <p>Current Price: ${data['current_price']:.2f}</p>
    <p>Change: {change_symbol} ${abs(price_change):.2f} ({abs(price_change_pct):.2f}%)</p>
</body>
</html>"""
    
    # Save
    with open('manus-test/finance/dashboard.html', 'w') as f:
        f.write(html_content)
    
    print("✓ Dashboard created!")

if __name__ == '__main__':
    create_dashboard()
