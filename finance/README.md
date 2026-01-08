# Tesla (TSLA) Stock Analysis Dashboard

## Overview
Complete automated pipeline for fetching, analyzing, and visualizing Tesla stock data.

## What's Included

### 1. Data Fetching (`fetch_data.py`)
- Fetches real-time Tesla stock data from Yahoo Finance via yfinance API
- Retrieves 1 year of historical data
- Captures key metrics: current price, 52-week high/low, volume, market cap
- Saves raw data to `tsla_data.json`

### 2. Data Analysis (`analyze_data.py`)
- Calculates technical indicators:
  - Moving Averages (10, 20, 50, 200-day)
  - Relative Strength Index (RSI)
  - Rolling Volatility (annualized)
  - Trend Analysis (linear regression)
- Generates actionable insights
- Saves analysis results to `tsla_analysis.json`

### 3. Visualization (`generate_charts.py`)
- Creates 4 professional charts:
  - Price chart with moving averages
  - Trading volume chart
  - RSI indicator chart
  - Volatility chart
- Uses matplotlib with dark theme
- Saves as high-resolution PNG images

### 4. Dashboard (`dashboard.html`)
- Beautiful, responsive HTML dashboard
- Displays all key metrics in card format
- Embeds all charts as base64 images (self-contained)
- Includes AI-generated insights
- Professional gradient design with hover effects

## Current Data Summary

**Tesla (TSLA) Stock - January 7, 2025**

- **Current Price:** $437.30
- **Daily Change:** +$4.34 (+1.00%)
- **52-Week Range:** $214.25 - $498.83
- **Volume:** 29.5M (0.4x average)
- **Market Cap:** $1.39T

**Technical Indicators:**
- 20-day MA: $462.91
- 50-day MA: $445.02
- RSI: 30.6 (Neutral)
- Volatility: 40.3% (annualized)
- 30-day trend: Strong Uptrend

**Key Insights:**
- 📈 Stock is up 1.00% from previous close
- 📊 Trading at 78.4% of 52-week range
- ⚠️ Price below both 20-day and 50-day moving averages (bearish signal)
- 📈 30-day trend shows strong uptrend (slope: 1.09)
- ⚪ RSI at 30.6 - Neutral territory
- 📊 Current volatility: 40.3% (annualized)
- 🔉 Low volume day - 0.4x average volume

## File Structure

```
manus-test/finance/
├── README.md              # This file
├── fetch_data.py          # Data fetching script
├── analyze_data.py        # Analysis script
├── generate_charts.py     # Visualization script
├── create_dashboard.py    # Dashboard generation script
├── dashboard.html         # Final interactive dashboard
├── tsla_data.json         # Raw stock data
├── tsla_analysis.json     # Analysis results
├── price_chart.png        # Price chart with MAs
├── volume_chart.png       # Volume chart
├── rsi_chart.png          # RSI indicator
└── volatility_chart.png   # Volatility chart
```

## How to Run

### Full Pipeline:
```bash
cd /workspace/content-framing/manus-test/finance
python3 fetch_data.py       # Fetch latest data
python3 analyze_data.py     # Analyze data
python3 generate_charts.py  # Create charts
python3 create_dashboard.py # Generate dashboard
```

### Individual Steps:
```bash
# Just fetch data
python3 fetch_data.py

# Just analyze (requires data)
python3 analyze_data.py

# Just create charts (requires analysis)
python3 generate_charts.py
```

## Technologies Used

- **Python 3** - Core programming language
- **yfinance** - Yahoo Finance API wrapper for real-time stock data
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computations
- **matplotlib** - Data visualization
- **HTML/CSS** - Dashboard presentation

## Features Demonstrated

✅ Real-time data fetching from free API (Yahoo Finance)
✅ Comprehensive technical analysis (MAs, RSI, volatility, trends)
✅ Professional visualizations with multiple chart types
✅ Self-contained HTML dashboard with embedded images
✅ Responsive design with modern UI/UX
✅ Automated insights generation
✅ Full data pipeline automation

## Dashboard Preview

The dashboard includes:
- Large price display with daily change
- 12 metric cards with key statistics
- AI-generated insights section
- 4 interactive charts
- Professional dark theme design
- Mobile-responsive layout

## Notes

- Data updates in real-time when scripts are re-run
- All charts embedded as base64 in HTML (no external dependencies)
- Dashboard is fully self-contained and portable
- Historical data spans 1 year (251 trading days)

---

**Created by Mogra Agent** | Demonstrating full-stack financial data analysis capabilities
