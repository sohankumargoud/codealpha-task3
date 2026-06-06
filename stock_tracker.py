stock_data = {
    "AAPL": ["Apple Inc.", 15000],
    "TSLA": ["Tesla Inc.", 21000],
    "GOOGL": ["Alphabet Inc.", 12000],
    "MSFT": ["Microsoft Corporation", 28000],
    "AMZN": ["Amazon.com Inc.", 11500],
    "NVDA": ["NVIDIA Corporation", 38000],
    "META": ["Meta Platforms Inc.", 25000],
    "NFLX": ["Netflix Inc.", 33500],
}

portfolio = []
total_value = 0

print("Stock Portfolio Tracker")
print("Default stocks and prices:")

for symbol, details in stock_data.items():
    print(symbol, "-", details[0], "- Rs.", details[1])

print("\nEnter stock details. Type 'done' when finished.")
print("If a stock is not in the list, you can enter its price manually.\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_data:
        company_name = input("Enter company name for " + stock_name + ": ")
        price = float(input("Enter price for " + stock_name + ": "))
        stock_data[stock_name] = [company_name, price]
    else:
        company_name = stock_data[stock_name][0]
        price = stock_data[stock_name][1]

    quantity = int(input("Enter quantity: "))
    investment = price * quantity
    total_value += investment

    portfolio.append([stock_name, company_name, quantity, price, investment])

    print("Investment for", stock_name, "is Rs.", investment)
    print()

print("\nPortfolio Summary")
print("-----------------")

for item in portfolio:
    print(
        item[0],
        "| Company:",
        item[1],
        "| Quantity:",
        item[2],
        "| Price: Rs.",
        item[3],
        "| Value: Rs.",
        item[4],
    )

print("\nTotal investment value: Rs.", total_value)