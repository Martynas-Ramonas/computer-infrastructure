#! /usr/bin/env python

# Dates and times.
import datetime as dt
from fileinput import filename

# Yahoo Finance data.
import yfinance as yf

#Download historical stock data over the last 5 days with 1-hour intervals.
data = yf.download(["NVDA", "AVGO", "ARM", "AMD", "IBM"], period="5d", interval="1h")

#Get the current date and time to create a unique filename.
timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")

# Create a unique filename.
filename = f"data/{timestamp}.csv"

# Save data to file.
data.to_csv(filename)