#Run "pip install yfinance" in a terminal

import yfinance as yf

tickers = ["GOOGL", "MSFT", "DIS", "META", "WMT", "TSLA", "NVDA", "AMZN", "RBLX", "AVGO"]

for count in range(0,10):
    stock = yf.Ticker(tickers[count])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info

    print(info["longName"])
    print(info["website"])
    print(tickers[count]+ " Current Price:", current_price)
    print("-------------------")
company=input("What do you want to look at? ")
stock = yf.Ticker(company)
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print(company+ " Current Price:", current_price)
