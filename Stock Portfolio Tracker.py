import pandas as pd

stockprices = {
    "apple" : 140,
    "google" : 180,
    "tesla" : 220,
    "samsung" : 175,
    "codealpha" : 329,
}

portfolio = []

manystocks = int(input("How many different stocks do you own? : "))
print(manystocks)

for i in range(manystocks):
    print(f"\nStocks {i+1}:")
    stockname = input("Enter the stock name(apple, google etc): ")
    quantity = int(input("Enter the Number of shares :"))

    if stockname in stockprices:
        prices = stockprices[stockname]
        totalvalue = prices * quantity
        portfolio.append([stockname,quantity,prices,totalvalue])
        print(f"{stockname}: {quantity} Shares x ${prices} = ${totalvalue}")
    else:
        print("Stock not found in the database.")


portfolio_df = pd.DataFrame(portfolio , columns=["Stock","Quantity","Price","Total Value"])

grandtotal = portfolio_df["Total Value"].sum()


print("\n Portfolio Summary:")
print(portfolio_df.to_string(index=False))
print(f"\n Total Portfolio Value: ${grandtotal}")

savechoice = input("\nDo you want to save your portfolio? (yes/no): ").lower()

if savechoice == "yes":
    portfolio_df.to_csv("portfolio.csv", index=False)
    with open("portfolio.txt", "w") as f:
        f.write(portfolio_df.to_string(index=False))
        f.write(f"\n\nTotal Portfolio Value: ${totalvalue}")
    print("Portfolio saved as 'portfolio.csv' and 'portfolio.txt'")
else:
    print("Data not saved. Program finished.")