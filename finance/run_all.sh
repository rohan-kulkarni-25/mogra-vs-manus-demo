#!/bin/bash
# Tesla Stock Analysis - Complete Pipeline
# This script runs the entire analysis pipeline from start to finish

echo "🚗 Tesla Stock Analysis Pipeline"
echo "=================================="
echo ""

echo "Step 1: Fetching latest stock data..."
python3 fetch_data.py
if [ $? -ne 0 ]; then
    echo "❌ Error fetching data"
    exit 1
fi
echo ""

echo "Step 2: Analyzing data and calculating indicators..."
python3 analyze_data.py
if [ $? -ne 0 ]; then
    echo "❌ Error analyzing data"
    exit 1
fi
echo ""

echo "Step 3: Generating visualizations..."
python3 generate_charts.py
if [ $? -ne 0 ]; then
    echo "❌ Error generating charts"
    exit 1
fi
echo ""

echo "Step 4: Creating dashboard..."
cd /workspace/content-framing && python3 << 'PYEOF'
import json
import base64
from datetime import datetime

# Load data
with open('manus-test/finance/tsla_data.json', 'r') as f:
    data = json.load(f)

with open('manus-test/finance/tsla_analysis.json', 'r') as f:
    analysis_data = json.load(f)

analysis = analysis_data['analysis']

# Encode images
def encode_img(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode()

price_chart = encode_img('manus-test/finance/price_chart.png')
volume_chart = encode_img('manus-test/finance/volume_chart.png')
rsi_chart = encode_img('manus-test/finance/rsi_chart.png')
volatility_chart = encode_img('manus-test/finance/volatility_chart.png')

# Calculate changes
price_change = data['current_price'] - data['previous_close']
price_change_pct = (price_change / data['previous_close']) * 100
change_color = '#00FF00' if price_change >= 0 else '#FF0000'
change_symbol = '▲' if price_change >= 0 else '▼'

def format_num(num, prefix='$'):
    if num is None:
        return 'N/A'
    if abs(num) >= 1e9:
        return f"{prefix}{num/1e9:.2f}B"
    elif abs(num) >= 1e6:
        return f"{prefix}{num/1e6:.1f}M"
    else:
        return f"{prefix}{num:,.0f}"

insights_html = ''.join(f'<div class="insight-item">{insight}</div>' for insight in analysis['insights'])

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tesla (TSLA) Stock Analysis Dashboard</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 100%); color: #e0e0e0; padding: 20px; line-height: 1.6; }}
        .container {{ max-width: 1400px; margin: 0 auto; }}
        .header {{ text-align: center; padding: 30px 0; border-bottom: 2px solid #00D9FF; margin-bottom: 30px; }}
        .header h1 {{ font-size: 2.5em; color: #00D9FF; margin-bottom: 10px; }}
        .price-header {{ background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); border-radius: 15px; padding: 30px; margin-bottom: 30px; box-shadow: 0 10px 30px rgba(0, 217, 255, 0.2); text-align: center; }}
        .current-price {{ font-size: 3.5em; font-weight: bold; color: #fff; margin-bottom: 10px; }}
        .price-change {{ font-size: 1.5em; font-weight: bold; color: {change_color}; }}
        .metrics-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-bottom: 30px; }}
        .metric-card {{ background: rgba(255, 255, 255, 0.05); border-radius: 10px; padding: 20px; border: 1px solid rgba(255, 255, 255, 0.1); transition: transform 0.2s; }}
        .metric-card:hover {{ transform: translateY(-5px); box-shadow: 0 5px 20px rgba(0, 217, 255, 0.3); }}
        .metric-label {{ color: #888; font-size: 0.9em; margin-bottom: 5px; text-transform: uppercase; letter-spacing: 1px; }}
        .metric-value {{ font-size: 1.8em; font-weight: bold; color: #00D9FF; }}
        .metric-subvalue {{ font-size: 0.9em; color: #aaa; margin-top: 5px; }}
        .chart-section {{ background: rgba(255, 255, 255, 0.03); border-radius: 15px; padding: 30px; margin-bottom: 30px; border: 1px solid rgba(255, 255, 255, 0.1); }}
        .chart-section h2 {{ color: #00D9FF; margin-bottom: 20px; font-size: 1.5em; }}
        .chart-section img {{ width: 100%; border-radius: 10px; margin-bottom: 15px; }}
        .insights {{ background: linear-gradient(135deg, #2a1a4e 0%, #3d2a5e 100%); border-radius: 15px; padding: 30px; margin-bottom: 30px; }}
        .insights h2 {{ color: #FFD700; margin-bottom: 20px; font-size: 1.8em; }}
        .insight-item {{ background: rgba(255, 255, 255, 0.05); padding: 15px; margin-bottom: 15px; border-radius: 8px; border-left: 4px solid #FFD700; font-size: 1.05em; }}
        .trend-indicator {{ display: inline-block; padding: 5px 15px; border-radius: 20px; font-weight: bold; font-size: 0.9em; }}
        .trend-bullish {{ background: rgba(0, 255, 0, 0.2); color: #00FF00; }}
        .trend-bearish {{ background: rgba(255, 0, 0, 0.2); color: #FF0000; }}
        .footer {{ text-align: center; padding: 30px 0; color: #666; border-top: 1px solid rgba(255, 255, 255, 0.1); margin-top: 30px; }}
        @media (max-width: 768px) {{
            .header h1 {{ font-size: 1.8em; }}
            .current-price {{ font-size: 2.5em; }}
            .metrics-grid {{ grid-template-columns: 1fr; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚗 Tesla (TSLA) Stock Analysis</h1>
            <div style="font-size: 1.1em; color: #888;">Comprehensive Technical Analysis Dashboard</div>
        </div>
        
        <div class="price-header">
            <div class="current-price">${data['current_price']:.2f}</div>
            <div class="price-change">{change_symbol} ${abs(price_change):.2f} ({abs(price_change_pct):.2f}%)</div>
            <div style="color: #aaa; margin-top: 15px; font-size: 0.9em;">Last Updated: {datetime.fromisoformat(data['timestamp']).strftime('%B %d, %Y at %I:%M %p')}</div>
        </div>
        
        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-label">Previous Close</div>
                <div class="metric-value">${data['previous_close']:.2f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Day Range</div>
                <div class="metric-value" style="font-size: 1.4em;">${data['day_low']:.2f} - ${data['day_high']:.2f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">52-Week High</div>
                <div class="metric-value">${data['fifty_two_week_high']:.2f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">52-Week Low</div>
                <div class="metric-value">${data['fifty_two_week_low']:.2f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Volume</div>
                <div class="metric-value">{format_num(data['volume'], '')}</div>
                <div class="metric-subvalue">Avg: {format_num(data['avg_volume'], '')}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Market Cap</div>
                <div class="metric-value">{format_num(data['market_cap'])}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">20-Day MA</div>
                <div class="metric-value">${analysis['ma_20_current']:.2f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">50-Day MA</div>
                <div class="metric-value">${analysis['ma_50_current']:.2f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">RSI (14)</div>
                <div class="metric-value">{analysis['rsi_current']:.1f}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Volatility</div>
                <div class="metric-value">{analysis['volatility_current']:.1f}%</div>
                <div class="metric-subvalue">Annualized</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">30-Day Change</div>
                <div class="metric-value" style="color: {'#00FF00' if analysis['price_change_30d'] >= 0 else '#FF0000'}">{analysis['price_change_30d']:+.2f}%</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Current Trend</div>
                <div class="metric-value"><span class="trend-indicator trend-{analysis['trend_direction']}">{analysis['trend']}</span></div>
            </div>
        </div>
        
        <div class="insights">
            <h2>📊 Key Insights</h2>
            {insights_html}
        </div>
        
        <div class="chart-section">
            <h2>📈 Price Chart with Moving Averages</h2>
            <img src="data:image/png;base64,{price_chart}" alt="Price Chart">
        </div>
        
        <div class="chart-section">
            <h2>📊 Trading Volume</h2>
            <img src="data:image/png;base64,{volume_chart}" alt="Volume Chart">
        </div>
        
        <div class="chart-section">
            <h2>📉 Relative Strength Index (RSI)</h2>
            <img src="data:image/png;base64,{rsi_chart}" alt="RSI Chart">
            <p style="color: #aaa; font-size: 0.9em; margin-top: 10px;">RSI above 70 indicates overbought conditions, below 30 indicates oversold conditions.</p>
        </div>
        
        <div class="chart-section">
            <h2>📊 Price Volatility (20-day Rolling)</h2>
            <img src="data:image/png;base64,{volatility_chart}" alt="Volatility Chart">
            <p style="color: #aaa; font-size: 0.9em; margin-top: 10px;">Annualized volatility - higher values indicate more price fluctuation.</p>
        </div>
        
        <div class="footer">
            <p style="font-size: 1.1em; margin-bottom: 10px;">📊 Data powered by Yahoo Finance via yfinance API</p>
            <p style="font-size: 0.9em; color: #888;">Built with Python, pandas, numpy, matplotlib</p>
            <p style="font-size: 0.85em; color: #666; margin-top: 15px;">Complete automated pipeline: Data Fetch → Analysis → Visualization → Dashboard</p>
        </div>
    </div>
</body>
</html>"""

with open('manus-test/finance/dashboard.html', 'w') as f:
    f.write(html)

print("✓ Dashboard created successfully!")
PYEOF

if [ $? -ne 0 ]; then
    echo "❌ Error creating dashboard"
    exit 1
fi
echo ""

echo "=================================="
echo "✅ Pipeline completed successfully!"
echo ""
echo "📊 Dashboard location: manus-test/finance/dashboard.html"
echo "📁 All files saved to: manus-test/finance/"
echo ""
echo "Open dashboard.html in your browser to view the results."
