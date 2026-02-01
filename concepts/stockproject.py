import yfinance as yf
import numpy as np
import pandas as pd

ticker_symbol = "RELIANCE.NS"

data = yf.Ticker(ticker_symbol)
hist = data.history(period = "180d")
hist['MA9'] = hist['Close'].rolling(window=9).mean()
hist['MA21'] = hist['Close'].rolling(window=21).mean()
hist['downtrend'] = hist['MA9'] < hist['MA21']
hist['downcross'] = np.where((hist['downtrend']==True) & (hist['downtrend'].shift(1)==False), hist['Close'], 'NaN')
hist['uptrend'] = hist['MA9'] > hist['MA21']
hist['upcross'] = np.where((hist['uptrend']==True) & (hist['uptrend'].shift(1)==False), hist['Close'], 'NaN')

# Initializing variables for tracking profit/loss
position = 0  # No stock position initially
buy_price = 0
sell_price = 0
profit_loss = 0

# Loop through the data and calculate profit/loss based on upcross/downcross
for i in range(1, len(hist)):
    # Buy signal (upcross) and ensure no position is held
    if pd.isna(hist['upcross'].iloc[i]) == False and position == 0:
        buy_price = hist['Close'].iloc[i]  # Buy at the upcross price
        position = 1  # Buy 1 share (or 1 unit of stock)
        print(f"Bought at {buy_price} on {hist.index[i]}")

    # Sell signal (downcross) and ensure a position is held
    elif pd.isna(hist['downcross'].iloc[i]) == False and position > 0:
        sell_price = hist['Close'].iloc[i]  # Sell at the downcross price
        profit_loss += sell_price - buy_price  # Calculate profit/loss for the trade
        position = 0  # No position after selling
        print(f"Sold at {sell_price} on {hist.index[i]}")
        print(f"Profit/Loss for this trade: {sell_price - buy_price}")
        print(f"Total Profit/Loss so far: {profit_loss}")

# Final profit/loss after all trades
if position > 0:  # If there's an open position at the end, sell at the last price
    sell_price = hist['Close'].iloc[-1]
    profit_loss += sell_price - buy_price  # Calculate final profit/loss
    print(f"Final position sold at {sell_price} on {hist.index[-1]}")
    print(f"Final Profit/Loss: {profit_loss}")
else:
    print(f"Final Profit/Loss: {profit_loss}")


hist.to_csv("Reliance_data.csv")

# import pandas as pd
# df = pd.read_csv("Reliance_data.csv")

import plotly.graph_objects as go
fig = go.Figure()

# Add the first line with a specific name
fig.add_trace(go.Scatter(x=hist.index, y=hist['MA9'], mode='lines', name='9 Moving Average'))

# Add a second line
fig.add_trace(go.Scatter(x=hist.index, y=hist['MA21'], mode='lines', name='21 Moving Average'))

# Add a third line
fig.add_trace(go.Scatter(x=hist.index, y=hist['Close'], mode='lines', name='Close'))

# Marker plot
fig.add_trace(go.Scatter(x=hist.index, y=hist['upcross'], mode='markers', marker= dict(size=10, color= "green"), name='up marker'))
fig.add_trace(go.Scatter(x=hist.index, y=hist['downcross'], mode='markers', marker= dict(size=10, color= "red"), name='down marker'))

fig.update_layout(title='Line Chart Example', showlegend=True)
fig.show()




