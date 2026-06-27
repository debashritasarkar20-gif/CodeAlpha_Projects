stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170
}

portfolio = {}

print("=" * 40)
print(" STOCK PORTFOLIO TRACKER")
print("=" * 40)

n = int(input("How many stocks do you own? "))

for i in range(n):

    stock = input("Enter Stock Name: ").upper()

    quantity = int(input("Enter Quantity: "))

    portfolio[stock] = quantity

total = 0

print("\nPortfolio Summary")

for stock, quantity in portfolio.items():

    if stock in stocks:

        value = stocks[stock] * quantity

        total += value

        print(stock, "=", quantity, "shares = $", value)

print("\nTotal Investment Value = $", total)

with open("portfolio.txt", "w") as file:

    file.write(f"Total Investment Value = ${total}")

print("Result saved in portfolio.txt")