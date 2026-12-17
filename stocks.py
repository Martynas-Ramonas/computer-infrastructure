#! /usr/bin/env python

# Financial data.
import yfinance as yf

# Get current date and time.
from datetime import datetime as dt

# Create folders and file paths.
from pathlib import Path

# Plotting.
import matplotlib.pyplot as plt

# Data manipulation.
import pandas as pd

# Functions to get stock data.
def get_data():
    """Download hourly stock prices, save them to CSV, and return the data."""

    #Download historical stock data over the last 5 days with 1-hour intervals.
    data = yf.download(["NVDA", "AVGO", "ARM", "AMD", "IBM"], period="5d", interval="1h")

    # Adding a check to make sure all 5 tickers have data. If any of them are missing, raise an error.
    # Had a problem where a random company would not download, "['AMD']: possibly delisted; no price data found  (period=5d)"
    # Don't save a download if any of the five tickers came back empty.
    if data is None or data.empty:
        raise ValueError("No prices downloaded. Try again.")

    expected_tickers = ["NVDA", "AVGO", "ARM", "AMD", "IBM"]
    close_prices = data["Close"].reindex(columns=expected_tickers)
    missing = close_prices.columns[close_prices.isna().all()]

    if len(missing) > 0:
        raise ValueError(f"No closing prices for {', '.join(missing)}. Try again.")

    # Set up the data folder.
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    # Create a filename using the current date and time.
    timestamp = dt.now().strftime("%Y%m%d-%H%M%S")
    filename = data_folder / f"{timestamp}.csv"

    # Save the prices and keep the hourly timestamps.
    data.to_csv(filename)
    print(f"Data saved to {filename}")
    return data

# Functions to plot stock data.
def plot_data():
    """Plot percentage changes from the newest CSV and save the chart."""
    # The timestamp in the filename puts the newest download last.
    csv_files = sorted(Path("data").glob("*.csv"))
    latest_csv = csv_files[-1]

    # Read both header rows and use the first column as the timestamp index.
    stock_data = pd.read_csv(latest_csv, header=[0, 1], index_col=0)

    print(f"Using: {latest_csv.name}")

    # Turn the CSV timestamps into actual dates.
    stock_data.index = pd.to_datetime(stock_data.index, utc=True)

    fig, ax = plt.subplots(figsize=(10, 5))

    # Give each hourly reading an evenly spaced position.
    closing_prices = stock_data["Close"]

    # Use each stock's first close as its starting point.
    first_close = closing_prices.iloc[0]

    # Compare every close with the starting price for that stock.
    percentage_change = (closing_prices - first_close) / first_close * 100

    percentage_change.reset_index(drop=True).plot(ax=ax)

    # Label only the first reading of each trading day.
    dates = closing_prices.index.strftime("%d %b")
    tick_positions = []
    for i in range(len(dates)):
        if i == 0 or dates[i] != dates[i - 1]:
            tick_positions.append(i)

    # Show the date range covered by the prices.
    start_date = closing_prices.index[0].strftime("%d %b %Y")
    end_date = closing_prices.index[-1].strftime("%d %b %Y")
    ax.set_title(f"Stock percentage change: {start_date} to {end_date}")
    ax.set_xticks(tick_positions, [dates[i] for i in tick_positions])
    ax.set_xlabel("Trading date (market closures omitted)")
    ax.set_ylabel("Percentage change from first close (%)")
    fig.tight_layout()

    # File name for the plot.
    plots_folder = Path("plots")
    plots_folder.mkdir(exist_ok=True)
    filename = plots_folder / f"{dt.now():%Y%m%d-%H%M%S}.png"

    # Save the plot to a file.
    fig.savefig(filename, dpi=300)

#Functions to plot stock data
if __name__ == "__main__":
    get_data()
    plot_data()