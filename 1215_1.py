import pandas as pd

stock1 = [120, 80, None, 60, 95, None, 110]

index_labels = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]
stock2 = pd.Series(stock1, index=index_labels)

stock3 = stock2.to_dict()

print("stock1:", stock1)
print("\nstock2:\n", stock2)
print("\nstock3:", stock3)
print("\nBanana 的庫存值:", stock2["Banana"])
print("缺失值數量:", stock2.isna().sum())

stock2.to_csv("0520_stock1.csv", header=["stock"], index_label="product")
print("\n已成功存檔為 0520_stock1.csv")