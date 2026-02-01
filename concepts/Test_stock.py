import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


indian_stock_tickers = [
    "RELIANCE.NS",  # Reliance Industries
    "TCS.NS",       # Tata Consultancy Services
    "HDFCBANK.NS",  # HDFC Bank
    "INFY.NS",      # Infosys
    "ICICIBANK.NS", # ICICI Bank
    "HINDUNILVR.NS",# Hindustan Unilever
    "BHARTIARTL.NS",# Bharti Airtel
    "SBIN.NS",      # State Bank of India
    "KOTAKBANK.NS", # Kotak Mahindra Bank
    "LT.NS"         # Larsen & Toubro
]

profits=[]
for x in indian_stock_tickers:
    data = yf.Ticker(x)
    hist = data.history(period = "365d")
    start_price = hist['Close'].iloc[0]
    end_price = hist['Close'].iloc[-1]
    price = start_price - end_price
    profits.append(price)
print(profits)

# Create a bar chart to visualize the profits
plt.figure(figsize=(10, 6))
plt.bar(indian_stock_tickers, profits, color='blue')
plt.xlabel('Companies')
plt.ylabel('Profit/Loss')
plt.title('Profit/Loss of Top 10 Companies (365 Days)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


