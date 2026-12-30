# Load sales.csv and add a total column
# Total revenue, and revenue per city
# Best-selling product by quantity
# Revenue per month (hint: pd.to_datetime)
# Save a per-city summary to sales_summary.xlsx


import numpy as np
import pandas as pd


df=pd.read_csv("sales.csv")

# add total column
df["total"]=df["qty"]*df["price"]
# print(df)


# total revenue
total_revenue=df["total"].sum()
print(f"Total revenue: {total_revenue}")



# revenue per city
revenue_per_city=df.groupby("city")["total"].sum()
sort_revenue_per_city=revenue_per_city.sort_values(ascending=False)

print(f"Revenue per city: {sort_revenue_per_city.index[0]} {sort_revenue_per_city.iloc[0]}")



# Best-selling product by quantity
revenue_per_product=df.groupby("product")["qty"].sum()
revenue_per_product_sort=revenue_per_product.sort_values(ascending=False)
print(f"Revenue per product {revenue_per_product_sort.index[0]} {revenue_per_product_sort.iloc[0]}")




# Revenue per month
df["date"]=pd.to_datetime(df["date"])
df=df.sort_values("date")
revenue_per_month=df.groupby(df["date"].dt.month_name(),sort=False)["total"].sum()
print(f"Renenue per month: {revenue_per_month}")



# save a per city summary to sales_summary.xlsx
revenue_per_city.to_csv("sales_summary.csv")
df.to_excel("sales_summary.xlsx",index=False)