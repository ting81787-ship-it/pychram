import pandas as pd

df_dict = pd.DataFrame({
    "商品名稱": ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"],
    "價格": [30, 20, 25, 60, 45, 35],
    "銷售量": [100, 150, 80, 60, 90, 54]
})

rows = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54]
]
df_list = pd.DataFrame(rows, columns=["商品名稱", "價格", "銷售量"])

print("df_dict 前 5 筆：")
print(df_dict.head())
print("\ndf_dict 後 5 筆：")
print(df_dict.tail())

print("\ndf_list 前 5 筆：")
print(df_list.head())
print("\ndf_list 後 5 筆：")
print(df_list.tail())

stats = df_dict.describe().round(2)
print("\n統計資訊（四捨五入至小數點後 2 位）：")
print(stats)

stats.to_csv("0520_stock2.csv")
print("\n已成功存檔為 0520_stock2.csv")