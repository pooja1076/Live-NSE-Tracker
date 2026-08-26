import yfinance as yf

stock = yf.Ticker("RELIANCE.NS")
data = stock.history(period="5d")
print(data[['Close']])

def signal(prices):
    avg = sum(prices)/len(prices)
    if prices[-1] > avg:
        return "BUY"
    elif prices[-1] < avg:
        return "SELL"
    else:
        return "HOLD"

prices = [100, 102, 101, 105, 107]
print(f"Signal: {signal(prices)}")
