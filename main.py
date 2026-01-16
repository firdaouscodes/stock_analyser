import yfinance as yf
import matplotlib.pyplot as plt
from datetime import datetime

print("Starting stock analysis...")

def fetch_stock_data(ticker, start_date, end_date):
    data = yf.download(ticker, start=start_date, end=end_date)
    if data.empty:
        raise ValueError("No data found for given ticker/date range")
    return data

def plot_stock_prices(data, ticker, start_date, end_date,):
    """
    ticker: stock symbol like "BBG"
    start_str: start date in British format, e.g., "01012024"
    end_str: end date in British format, e.g., "28082025"
    """
    # # Fix: Typo in strptime, it's not 'striptime'
    # start_date = datetime.strptime(start_str, "%d%m%Y").date()
    # end_date = datetime.strptime(end_str, "%d%m%Y").date()

    # # Fix: Typo in variable name 'end__date'
    # data = yf.download(ticker, start=start_date, end=end_date)
    # if data.empty:
    #     print("No data found. Check the ticker or date range.")
    #     return
    # Fix: 'colour' should be 'color'
    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data["Close"], label="Closing Price", color="purple")
    plt.title(f"{ticker} Stock Price from {start_date} to {end_date}")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.grid(True)  # Turns on grid in the background
    plt.legend()    # Shows the "Closing Price" label
    plt.tight_layout()  # Fix: 'tight_lyout' should be 'tight_layout'
    plt.show()      # Displays the plot
   

def main():
    ticker = input("Enter ticker: ").upper()

    start_date = datetime.strptime("01012024", "%d%m%Y").date()#the long numbers are dates written as text.
    end_date = datetime.strptime("01012025", "%d%m%Y").date()

    data = fetch_stock_data(ticker, start_date, end_date)
    plot_stock_prices(data, ticker, start_date, end_date)

if __name__ == "__main__":
    main()
# IT WORKS HOORAY!!

