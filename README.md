# Inverse Burry Selection 📉🚀

An open-source quantitative project tracking the 13F filings of Michael Burry (Scion Asset Management) to build a purely **inverse** portfolio. 

## The Meme & The Rationale
Michael Burry famously predicted the 2008 housing crash ("The Big Short"), but his recent track record in the post-COVID bull market is often criticized for being "early or wrong" (e.g., shorting TSLA, ARKK, SPY, QQQ right before massive rallies). This project mathematically explores the hypothesis: **What if we treat him as a contrarian indicator?**

## Trading Rules
- If Burry goes **LONG**, we go **SHORT** (-1x).
- If Burry buys **PUTS** (Shorts), we go **LONG** (+1x).
- Portfolio rebalances are simulated based on 13F filing dates (which inherently have up to a 45-day lag from the end of the quarter).
- When there are no active inverse signals, the portfolio holds **cash** (0% return). 

## Backtest Performance (2021 - 2026)

![Inverse Burry vs S&P 500](anti_burry_performance.png)

*Note: The strategy suffers from severe "cash drag" because it only takes positions when explicit 13F filings are active. During massive bull runs where Burry is largely inactive or holding small caps, the portfolio misses out on market beta.*

## Usage

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the backtest:
   ```bash
   python3 backtest.py
   ```

## Disclaimer
This project is for educational and entertainment purposes (Meme Finance) only. 13F filings are delayed and do not represent real-time holdings. Do not use this for actual trading.
