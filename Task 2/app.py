
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 300
}

def display_available_stocks():
    print("\nAvailable Stocks and Prices (USD):")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

def calculate_investment():
    total_investment = 0
    portfolio = {}

    while True:
        stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
        if stock_name == "DONE":
            break
        if stock_name not in stock_prices:
            print("❌ Stock not found! Please enter a valid symbol.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            cost = stock_prices[stock_name] * quantity
            total_investment += cost
            portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
            print(f"✔ Added {quantity} shares of {stock_name} worth ${cost}")
        except ValueError:
            print("❌ Please enter a valid number for quantity.")

    return portfolio, total_investment

def save_to_file(portfolio, total):
    choice = input("\nDo you want to save results to file? (y/n): ").lower()
    if choice == 'y':
        filename = "portfolio_summary.csv"
        with open(filename, "w") as f:
            f.write("Stock,Quantity,Price per Share,Total Value\n")
            for stock, qty in portfolio.items():
                value = stock_prices[stock] * qty
                f.write(f"{stock},{qty},{stock_prices[stock]},{value}\n")
            f.write(f"\nTotal Investment,,,{total}\n")
        print(f"💾 Portfolio saved to {filename}")

if __name__ == "__main__":
    print("📈 Welcome to Stock Portfolio Tracker 📉")
    display_available_stocks()

    portfolio, total = calculate_investment()
    

    print("\n==== Portfolio Summary ====")
    for stock, qty in portfolio.items():
        print(f"{stock} - {qty} shares @ ${stock_prices[stock]} each")
    print(f"\n💰 Total Investment Value: ${total}")

    save_to_file(portfolio, total)
