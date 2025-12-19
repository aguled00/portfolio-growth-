import yfinance as yf 
import pandas as pd  
import matplotlib.pyplot as plt


stocks = ["TSLA", "AAPL", "GOOG", "MSFT"]
start_date = "2025-01-01"
end_date = "2025-12-10"

def prices1(): 
    data = yf.download(stocks, start= start_date, end = end_date)
    prices = data["Close"]
    return prices
price = prices1()

def daily1():
    daily_return = price.pct_change()
    daily_return = daily_return.fillna(0)
    return daily_return
daily = daily1()

user_money = int(input("How much money are you puting in to the investment: "))

def investment1():
    cumulative_return = user_money * (1 + daily).cumprod()
    return cumulative_return
invest = investment1()

plt.figure(figsize=(12,8))

for i, ticker in enumerate(stocks):
    plt.subplot(2, 2, i + 1)
    plt.plot(invest[ticker])                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
    plt.title(f"{ticker} growth")
    plt.xlabel("DATE")
    plt.ylabel("Money value")
    plt.grid(True)

plt.tight_layout()
plt.show()
