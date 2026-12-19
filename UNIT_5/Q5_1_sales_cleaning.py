# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 5
# Question: 5.1

import os
import numpy as np
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 20)

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------- STEP 1: DATAFRAME (NaN + 2 duplicate rows jaanbujh ke) ----------
data = {
    "Order_ID":   [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    "Date":       ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-05",
                   "2026-12-06", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10",
                   "2026-12-11", "2026-12-12", "2026-12-13", "2026-12-14", "2026-12-15"],
    "Region":     ["North", "South", "East", "West", "North", np.nan, "East", "West",
                   "North", "South", "East", "West", "North", "South", "East"],
    "Category":   ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing",
                   "Grocery", np.nan, "Electronics", "Clothing", "Grocery",
                   "Electronics", "Clothing", "Grocery", "Electronics", "Clothing"],
    "Product":    ["Laptop", "Jeans", "Rice", "Phone", "Shirt", "Wheat", "Tablet", "Phone",
                   "Jacket", "Oil", "Laptop", "Saree", "Sugar", "Phone", "Shirt"],
    "Units_Sold": [5, 20, 50, 10, 25, np.nan, 8, 12, 15, 40, 6, 18, np.nan, 9, 30],
    "Unit_Price": [55000, 1500, 60, 20000, 800, 45, np.nan, 20000, 3500, 150,
                   55000, 2500, 50, 20000, np.nan],
}
df = pd.DataFrame(data)

# 2 duplicate rows jodna (Order 103 aur 108 ki copy)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)

print("=== ORIGINAL DATA ===")
print(df)
print("\nShape:", df.shape)
print("\nMissing values per column:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---------- STEP 2: DUPLICATES HATANA ----------
df = df.drop_duplicates().reset_index(drop=True)
print("\nShape after removing duplicates:", df.shape)

# ---------- STEP 3: MISSING VALUES IMPUTE (median / mode) ----------
# numeric columns -> median
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median()).round().astype(int)
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
# text columns -> mode (sabse zyada aane wali value)
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

df["Date"] = pd.to_datetime(df["Date"])
print("\nMissing values after cleaning:\n", df.isnull().sum())

# ---------- STEP 4: TOTAL_SALES (Series arithmetic) ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\n=== CLEANED DATA ===")
print(df)

# ---------- STEP 5: DATA ALIGNMENT DEMO ----------
sales_by_order = df.set_index("Order_ID")["Total_Sales"]          # index = Order_ID
shipping = pd.Series({101: 500, 102: 300, 103: 400})              # sirf 3 orders ka shipping
print("\nWithout fill (index align hota hai, baaki NaN):")
print((sales_by_order + shipping).head(6))
print("\nWith add(fill_value=0):")
print(sales_by_order.add(shipping, fill_value=0).head(6))

# ---------- STEP 6: loc / iloc ----------
print("\n--- loc: North region ke orders ---")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])

print("\n--- loc: Total_Sales > 50000 ---")
print(df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Category", "Total_Sales"]])

print("\n--- iloc: pehli 5 rows, pehle 4 columns ---")
print(df.iloc[:5, :4])

# ---------- STEP 7: GROUPBY + AGG ----------
print("\n--- Region-wise summary ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- Category-wise summary ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n--- Region + Category ---")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"]))

# ---------- STEP 8: DESCRIBE ----------
print("\n--- describe() ---")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

# cleaned data save karna (Unit_5 folder mein)
out = os.path.join(BASE, "cleaned_sales.csv")
df.to_csv(out, index=False)
print("\nCleaned data saved:", out)