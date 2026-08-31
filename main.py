import yfinance as yf
import pandas as pd
import numpy as np
tickers_list = ["ORCL", "META", "NVDA", "TSLA", "SPCX", "AAPL", "AMZN", "MSFT", "GOOGL", "NFLX", "BA", "AIR", "LMT"]
tickers = yf.Tickers(" ".join(tickers_list))
Oracle = "ORCL"
data =yf.download(tickers_list, period="5y", interval="1d", auto_adjust=False)
adj_close_data = data['Adj Close']
print(data.head())
adj_close_data.to_csv("stock_data.csv")
