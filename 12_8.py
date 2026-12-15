
# =====================================================
# 商品庫存管理系統：完整資料分析專題
# 使用工具：Python / Pandas / NumPy / Matplotlib
# =====================================================

import os
import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog


# =====================================================
# 第一階段：基本設定與讀取資料
# =====================================================

print("\n========== 商品庫存管理系統 ==========")

# 選擇 CSV 檔案
root = Tk()
root.withdraw()

csv_path = filedialog.askopenfilename(
    title="請選擇商品庫存 CSV 檔案",
    filetypes=[("CSV Files", "*.csv")]
)

root.destroy()

if not csv_path:
    print("沒有選擇檔案，程式結束。")
    sys.exit()

# 讀取 CSV，嘗試不同編碼
try:
    df = pd.read_csv(csv_path, encoding="utf-8-sig")
except UnicodeDecodeError:
    try:
        df = pd.read_csv(csv_path, encoding="cp950")
    except UnicodeDecodeError:
        df = pd.read_csv(csv_path, encoding="big5")

print("\n資料讀取成功！")
print("資料筆數：", len(df))
print("資料欄位數：", len(df.columns))

print("\n資料預覽：")
print(df.head())


# 建立分析結果資料夾
output_folder = os.path.join(
    os.path.dirname(csv_path),
    "分析結果"
)

os.makedirs(output_folder, exist_ok=True)

# 備份原始資料
df_original = df.copy()


# =====================================================
# 第二階段：資料初步檢查
# =====================================================

print("\n========== 第二階段：資料初步檢查 ==========")

print("\n資料基本資訊：")
df.info()

print("\n各欄位缺失值：")
print(df.isnull().sum())

print("\n重複資料筆數：")
print(df.duplicated().sum())

print("\n數值資料統計：")
print(df.describe())


# =====================================================
# 第三階段：資料清理
# =====================================================

print("\n========== 第三階段：資料清理 ==========")

# 移除完全重複的資料
df = df.drop_duplicates().copy()

# 數值欄位
numeric_columns = [
    "Stock_Quantity",
    "Reorder_Level",
    "Reorder_Quantity",
    "Unit_Price",
    "Sales_Volume",
    "Inventory_Turnover_Rate"
]

for col in numeric_columns:
    if col in df.columns:

        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

        # 使用中位數補齊缺失值
        if df[col].isnull().any():
            median_value = df[col].median()

            if pd.notna(median_value):
                df[col] = df[col].fillna(median_value)
            else:
                df[col] = df[col].fillna(0)


# 日期欄位
date_columns = [
    "Date_Received",
    "Last_Order_Date",
    "Expiration_Date"
]

for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(
            df[col], errors="coerce"
        )

# 文字欄位
text_columns = df.select_dtypes(
    include=["object", "string"]
).columns

for col in text_columns:
    df[col] = df[col].fillna("未提供")

print("資料清理完成！")

print("\n清理後資料筆數：", len(df))

print("\n清理後缺失值：")
print(df.isnull().sum())


# =====================================================
# 第四階段：基本數據分析
# =====================================================

print("\n========== 第四階段：基本數據分析 ==========")

# 商品總數
print("\n商品總數：", len(df))

# 商品類別
if "Catagory" in df.columns:

    print("\n商品類別統計：")
    print(df["Catagory"].value_counts())

# 商品狀態
if "Status" in df.columns:

    print("\n商品狀態統計：")
    print(df["Status"].value_counts())

# 庫存數量
if "Stock_Quantity" in df.columns:

    print("\n庫存數量統計：")
    print(df["Stock_Quantity"].describe())

# 商品銷售量
if "Sales_Volume" in df.columns:

    print("\n銷售量統計：")
    print(df["Sales_Volume"].describe())

# 庫存周轉率
if "Inventory_Turnover_Rate" in df.columns:

    print("\n庫存周轉率統計：")
    print(df["Inventory_Turnover_Rate"].describe())


# =====================================================
# 第五階段：庫存狀況分析
# =====================================================

print("\n========== 第五階段：庫存狀況分析 ==========")

# 判斷是否需要補貨
if all(col in df.columns for col in [
    "Stock_Quantity",
    "Reorder_Level"
]):

    df["Inventory_Warning"] = np.where(
        df["Stock_Quantity"] <= df["Reorder_Level"],
        "需要補貨",
        "庫存正常"
    )

    print("\n庫存警示統計：")
    print(df["Inventory_Warning"].value_counts())

    # 顯示需要補貨的商品
    shortage = df[
        df["Inventory_Warning"] == "需要補貨"
    ]

    print("\n需要補貨的商品：")

    if len(shortage) > 0:
        print(shortage[
            ["Product_ID", "Product_Name",
             "Stock_Quantity", "Reorder_Level"]
        ].to_string(index=False))
    else:
        print("目前沒有需要補貨的商品。")


# 計算庫存總價值
if all(col in df.columns for col in [
    "Stock_Quantity",
    "Unit_Price"
]):

    df["Inventory_Value"] = (
        df["Stock_Quantity"] * df["Unit_Price"]
    )

    print("\n庫存總價值：")
    print(round(df["Inventory_Value"].sum(), 2))


# =====================================================
# 第六階段：資料視覺化
# =====================================================

print("\n========== 第六階段：資料視覺化 ==========")

# 中文字型設定
plt.rcParams["font.sans-serif"] = [
    "Microsoft JhengHei",
    "Microsoft YaHei",
    "Arial Unicode MS"
]

plt.rcParams["axes.unicode_minus"] = False


# 圖表1：商品狀態圓餅圖
if "Status" in df.columns:

    status_count = df["Status"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        status_count,
        labels=status_count.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("商品狀態分布")

    plt.savefig(
        os.path.join(output_folder, "01_商品狀態.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# 圖表2：商品類別長條圖
if "Catagory" in df.columns:

    category_count = df["Catagory"].value_counts()

    plt.figure(figsize=(10, 6))

    category_count.plot(kind="bar")

    plt.title("商品類別分布")
    plt.xlabel("商品類別")
    plt.ylabel("商品數量")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        os.path.join(output_folder, "02_商品類別.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# 圖表3：庫存數量前10名
if all(col in df.columns for col in [
    "Product_Name",
    "Stock_Quantity"
]):

    top_stock = df.nlargest(10, "Stock_Quantity")

    plt.figure(figsize=(10, 6))

    plt.barh(
        top_stock["Product_Name"],
        top_stock["Stock_Quantity"]
    )

    plt.title("庫存數量前10名商品")
    plt.xlabel("庫存數量")
    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(
        os.path.join(output_folder, "03_庫存排行.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# 圖表4：商品銷售量前10名
if all(col in df.columns for col in [
    "Product_Name",
    "Sales_Volume"
]):

    top_sales = df.nlargest(10, "Sales_Volume")

    plt.figure(figsize=(10, 6))

    plt.barh(
        top_sales["Product_Name"],
        top_sales["Sales_Volume"]
    )

    plt.title("商品銷售量前10名")
    plt.xlabel("銷售量")
    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(
        os.path.join(output_folder, "04_銷售排行.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# 圖表5：庫存周轉率前10名
if all(col in df.columns for col in [
    "Product_Name",
    "Inventory_Turnover_Rate"
]):

    top_turnover = df.nlargest(
        10, "Inventory_Turnover_Rate"
    )

    plt.figure(figsize=(10, 6))

    plt.barh(
        top_turnover["Product_Name"],
        top_turnover["Inventory_Turnover_Rate"]
    )

    plt.title("庫存周轉率前10名")
    plt.xlabel("庫存周轉率")
    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(
        os.path.join(output_folder, "05_周轉率排行.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# 圖表6：庫存補貨警示圓餅圖
if "Inventory_Warning" in df.columns:

    warning_count = df["Inventory_Warning"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        warning_count,
        labels=warning_count.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("庫存補貨警示分布")

    plt.savefig(
        os.path.join(output_folder, "06_補貨警示.png"),
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# =====================================================
# 第七階段：分析結果整理
# =====================================================

print("\n========== 第七階段：分析結果 ==========")

print("商品總數：", len(df))

if "Stock_Quantity" in df.columns:

    print(
        "平均庫存數量：",
        round(df["Stock_Quantity"].mean(), 2)
    )

if "Sales_Volume" in df.columns:

    print(
        "平均銷售量：",
        round(df["Sales_Volume"].mean(), 2)
    )

if "Inventory_Turnover_Rate" in df.columns:

    print(
        "平均庫存周轉率：",
        round(df["Inventory_Turnover_Rate"].mean(), 2)
    )

if "Inventory_Warning" in df.columns:

    print(
        "需要補貨商品數量：",
        (df["Inventory_Warning"] == "需要補貨").sum()
    )

if "Inventory_Value" in df.columns:

    print(
        "庫存總價值：",
        round(df["Inventory_Value"].sum(), 2)
    )


# =====================================================
# 第八階段：匯出分析資料
# =====================================================

print("\n========== 第八階段：資料匯出 ==========")

# 匯出清理後資料
df.to_csv(
    os.path.join(
        output_folder,
        "Cleaned_Inventory_Data.csv"
    ),
    index=False,
    encoding="utf-8-sig"
)

# 匯出需要補貨的商品清單
if "Inventory_Warning" in df.columns:

    shortage.to_csv(
        os.path.join(
            output_folder,
            "需要補貨的商品.csv"
        ),
        index=False,
        encoding="utf-8-sig"
    )

print("資料匯出完成！")

print("\n分析結果儲存位置：")
print(output_folder)

print("\n================================")
print("所有庫存分析程式執行完畢！")
print("================================")