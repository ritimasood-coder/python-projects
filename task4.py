stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330
}

total = 0

n = int(input("How many different stocks do you own? "))

for i in range(n):

    stock = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        investment = stock_prices[stock] * quantity
        total += investment
    else:
        print("Stock not found.")

print("Total Investment =", total)

with open("portfolio.txt", "w") as file:
    file.write("Total Investment = " + str(total))

print("Saved to portfolio.txt")