import pandas as pd

# CSV 檔請與本程式放在同一個資料夾
FILE = "Grocery_Inventory_and_Sales_Dataset.csv"
DISCOUNT = 0.9  # 9 折

df = pd.read_csv(FILE)

# 單價原本是文字（例如 "$4.50 "），先轉成數字
df["Unit_Price"] = df["Unit_Price"].str.replace(r"[$,\s]", "", regex=True).astype(float)

# 1. 每個商品的總庫存價值 = 庫存數量 × 單價
df["Inventory_Value"] = df["Stock_Quantity"] * df["Unit_Price"]

# 3. 9 折後收入 = 銷售量 × 單價 × 0.9
df["Revenue"] = df["Sales_Volume"] * df["Unit_Price"]
df["Discounted_Revenue"] = df["Revenue"] * DISCOUNT

# 同名商品加總
summary = df.groupby("Product_Name")[
    ["Stock_Quantity", "Sales_Volume", "Inventory_Value", "Revenue", "Discounted_Revenue"]
].sum()

print("=== 1. 每個商品的總庫存價值（前 10 筆）===")
print(df[["Product_ID", "Product_Name", "Stock_Quantity", "Unit_Price", "Inventory_Value"]]
      .head(10).to_string(index=False))
print(f"全部總庫存價值：${df['Inventory_Value'].sum():,.2f}")

# 2. 最暢銷
best_name = summary["Sales_Volume"].idxmax()
print("\n=== 2. 最暢銷 ===")
print(f"銷售量最高的品名：{best_name}（{summary.loc[best_name, 'Sales_Volume']:,}）")

max_sales = df["Sales_Volume"].max()
top_items = df[df["Sales_Volume"] == max_sales]
print(f"單一品項最高銷售量：{max_sales}，共 {len(top_items)} 個品項並列")
print(top_items[["Product_ID", "Product_Name"]].to_string(index=False))

top_revenue = summary["Discounted_Revenue"].idxmax()
print(f"9 折後收入最高的品名：{top_revenue}（${summary.loc[top_revenue, 'Discounted_Revenue']:,.2f}）")

print("\n=== 3. 9 折後收入 ===")
print(f"原價總收入：${df['Revenue'].sum():,.2f}")
print(f"9 折後總收入：${df['Discounted_Revenue'].sum():,.2f}")

# 匯出結果（utf-8-sig 讓 Excel 正確顯示中文）
df.to_csv("result_detail.csv", index=False, encoding="utf-8-sig")
summary.sort_values("Sales_Volume", ascending=False).to_csv("result_summary.csv", encoding="utf-8-sig")
print("\n已輸出 result_detail.csv 與 result_summary.csv")