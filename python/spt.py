import yfinance as yf
import pandas as pd
import os

PORTFOLIO_FILE = "portfolio.csv"

# Initialize portfolio file if not exists
def init_portfolio():
    if not os.path.exists(PORTFOLIO_FILE):
        df = pd.DataFrame(columns=["Ticker", "Shares", "Buy Price"])
        df.to_csv(PORTFOLIO_FILE, index=False)

# Add a stock to the portfolio
def add_stock(ticker, shares, buy_price):
    df = pd.read_csv(PORTFOLIO_FILE)
    new_row = {"Ticker": ticker.upper(), "Shares": shares, "Buy Price": buy_price}
    df = df._append(new_row, ignore_index=True)
    df.to_csv(PORTFOLIO_FILE, index=False)
    print(f"✅ Added {shares} shares of {ticker} at ${buy_price}")

# Show portfolio with live prices
def show_portfolio():
    df = pd.read_csv(PORTFOLIO_FILE)
    if df.empty:
        print("📂 Portfolio is empty. Add some stocks first!")
        return

    tickers = df["Ticker"].tolist()
    prices = {}
    for ticker in tickers:
        stock = yf.Ticker(ticker)
        price = stock.history(period="1d")["Close"].iloc[-1]
        prices[ticker] = price

    df["Current Price"] = df["Ticker"].map(prices)
    df["Current Value"] = df["Shares"] * df["Current Price"]
    df["Invested"] = df["Shares"] * df["Buy Price"]
    df["P/L"] = df["Current Value"] - df["Invested"]

    print("\n📊 Portfolio Summary:")
    print(df.to_string(index=False))
    print("\n💰 Total Invested: $", round(df["Invested"].sum(), 2))
    print("📈 Current Value: $", round(df["Current Value"].sum(), 2))
    print("🟢 Total P/L: $", round(df["P/L"].sum(), 2))

# Simple menu system
def menu():
    init_portfolio()
    while True:
        print("\n=== Stock Portfolio Tracker ===")
        print("1. Add Stock")
        print("2. Show Portfolio")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            ticker = input("Enter stock ticker (e.g., AAPL, TSLA): ")
            shares = float(input("Enter number of shares: "))
            buy_price = float(input("Enter buy price per share: "))
            add_stock(ticker, shares, buy_price)
        elif choice == "2":
            show_portfolio()
        elif choice == "3":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again!")

if __name__ == "__main__":
    menu()
