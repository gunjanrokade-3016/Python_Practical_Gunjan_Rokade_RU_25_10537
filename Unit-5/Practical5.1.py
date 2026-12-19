# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation
# Gunjan_Rokade_10537
import numpy as np
import pandas as pd
 
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015],
    "Date": pd.date_range("2026-01-01", periods=15, freq="3D"),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", np.nan, "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing",
                 "Grocery", "Electronics", "Clothing", "Grocery", "Electronics",
                 "Clothing", np.nan, "Grocery", "Electronics", "Clothing"],
    "Product": ["Laptop", "Jeans", "Rice", "Phone", "Shirt", "Oil", "Tablet",
                "Jacket", "Wheat", "Camera", "Shoes", "Socks", "Sugar", "TV", "Cap"],
    "Units_Sold": [5, 20, 50, 10, 15, np.nan, 8, 12, 40, 3, 25, 60, 45, 4, np.nan],
    "Unit_Price": [55000, 1500, 60, 25000, 800, 150, 30000, 3000, 45, np.nan,
                   2000, 100, 50, 40000, 300],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)       # 2 duplicate rows
 
print("Raw data shape:", df.shape)
print("Missing values:\n", df.isna().sum())
 
# ---- Remove duplicates ----
df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:", df.shape)
 
# ---- Impute: numeric -> median, categorical -> mode ----
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
 
# ---- Total_Sales via Series arithmetic ----
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\nCleaned data:\n", df)
 
# ---- loc / iloc filtering ----
print("\nHigh-value orders (loc):\n", df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, first 4 cols (iloc):\n", df.iloc[:3, :4])
 
# ---- Grouped summaries ----
print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
 
# ---- Descriptive statistics ----
print("\nDescribe:\n", df.describe())
