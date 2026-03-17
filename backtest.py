import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

print("Fetching historical data since 2020...")

trades = [
    {"ticker": "TSLA", "start": "2021-05-17", "end": "2021-11-15", "burry_dir": -1},
    {"ticker": "ARKK", "start": "2021-08-16", "end": "2021-11-15", "burry_dir": -1},
    {"ticker": "AAPL", "start": "2022-05-16", "end": "2022-08-15", "burry_dir": -1},
    {"ticker": "SPY", "start": "2023-08-14", "end": "2023-11-14", "burry_dir": -1},
    {"ticker": "QQQ", "start": "2023-08-14", "end": "2023-11-14", "burry_dir": -1},
    {"ticker": "BABA", "start": "2023-05-15", "end": "2024-05-15", "burry_dir": 1},
    {"ticker": "JD", "start": "2023-05-15", "end": "2024-05-15", "burry_dir": 1},
]

tickers = list(set([t["ticker"] for t in trades])) + ["SPY"]
# Ensure we fetch enough data
data = yf.download(tickers, start="2020-01-01", end="2026-03-17", progress=False)['Close']

dates = data.index
portfolio_returns = pd.Series(0.0, index=dates)

daily_returns = data.pct_change().fillna(0)

# Build the portfolio returns
for trade in trades:
    ticker = trade["ticker"]
    start_date = pd.to_datetime(trade["start"])
    end_date = pd.to_datetime(trade["end"])
    our_position = -1 * trade["burry_dir"]
    mask = (daily_returns.index >= start_date) & (daily_returns.index <= end_date)
    portfolio_returns[mask] += daily_returns[ticker][mask] * our_position

# Start tracking from 2021-05-01 (when the first trade effectively kicks in)
start_idx = pd.to_datetime("2021-05-01")
mask_plot = portfolio_returns.index >= start_idx

# Calculate cumulative products
cum_strategy = (1 + portfolio_returns[mask_plot]).cumprod()
cum_spy = (1 + daily_returns["SPY"][mask_plot]).cumprod()

plt.figure(figsize=(14, 7))
# Use dark background style for a cool terminal look
plt.style.use('dark_background')

# Plot lines
plt.plot(cum_strategy.index, cum_strategy.values, label='Inverse Burry Portfolio', color='#ff3333', linewidth=2.5)
plt.plot(cum_spy.index, cum_spy.values, label='S&P 500 Benchmark (SPY)', color='#00bfff', alpha=0.8, linewidth=1.5)

# Add some key event annotations
events = [
    ("2021-05-17", "Shorts TSLA", cum_strategy),
    ("2022-05-16", "Shorts AAPL", cum_strategy),
    ("2023-08-14", "Shorts SPY/QQQ", cum_strategy),
    ("2024-05-15", "Longs BABA/JD Ends", cum_strategy)
]
for date_str, text, s_data in events:
    date_dt = pd.to_datetime(date_str)
    if date_dt in s_data.index:
        y_val = s_data.loc[date_dt]
        plt.annotate(text, (date_dt, y_val), xytext=(10, 20), 
                     textcoords='offset points', color='white',
                     arrowprops=dict(arrowstyle='->', color='gray'))

# Styling
plt.title('Inverse Michael Burry Strategy Net Value vs S&P 500 (2021-2026)', fontsize=16, pad=20)
plt.ylabel('Net Value (Base = 1.0)', fontsize=12)
plt.xlabel('Date', fontsize=12)
plt.grid(True, alpha=0.15, linestyle='--')
plt.legend(loc='upper left', fontsize=12)
plt.tight_layout()

# Save locally
out_path = '/Users/vino/.openclaw/workspace/burry-selection/anti_burry_performance.png'
plt.savefig(out_path, dpi=300)
print(out_path)
