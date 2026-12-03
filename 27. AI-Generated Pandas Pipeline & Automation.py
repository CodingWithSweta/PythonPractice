
# import pandas as pd

# # =====================================
# # 1. LOAD RAW CSV FILE
# # =====================================

# df = pd.read_csv("Day27_Raw_sales_data.csv")
# print("Raw Loaded :,df.shape[0]")

# # =====================================
# # 2. CLEAN CUSTOMER NAME, CITY & STATE
# # # =====================================

# df["Customer_Name"] = df["Customer_Name"].str.strip().str.title()
# df["City"] = df["City"].str.strip().str.title()
# df["State"] = df["State"].str.strip().str.title()

# # # =====================================
# # # 3. REMOVE DUPLICATE ORDERS
# # # =====================================

# df = df.drop_duplicates(subset=["Order_ID"], keep="first")
# print(df)
# # # =====================================
# # 4. CONVERT NUMERIC COLUMNS
# # =====================================

# numeric_columns = ["Quantity", "Unit_Price", "Discount"]

# for col in numeric_columns:
#     df[col] = pd.to_numeric(df[col], errors="coerce")

# # =====================================
# # 5. CALCULATE TOTAL SALES
# # =====================================

# df["Total_Sales"] = (
#     df["Quantity"] * df["Unit_Price"]
# ) - df["Discount"]

# # =====================================
# # 6. CATEGORIZE ORDERS
# # =====================================

# def order_category(sales):

#     if pd.isna(sales):
#         return "Unknown"
#     elif sales >= 10000:
#         return "High"
#     elif sales >= 5000:
#         return "Medium"
#     else:
#         return "Low"

# df["Order_Category"] = df["Total_Sales"].apply(order_category)

# # =====================================
# # 7. SUMMARY REPORT - SALES BY CITY
# # =====================================

# city_summary = (
#     df.groupby("City")["Total_Sales"]
#     .sum()
#     .reset_index()
# )

# city_summary = city_summary.sort_values(
#     by="Total_Sales",
#     ascending=False
# )

# # =====================================
# # 8. SUMMARY REPORT - SALES BY PRODUCT CATEGORY
# # =====================================

# category_summary = (
#     df.groupby("Product_Category")["Total_Sales"]
#     .sum()
#     .reset_index()
# )

# category_summary = category_summary.sort_values(
#     by="Total_Sales",
#     ascending=False
# )

# # =====================================
# # 9. EXPORT CSV FILES
# # =====================================

# df.to_csv("Cleaned_Sales_Data.csv", index=False)

# city_summary.to_csv("Sales_By_City.csv", index=False)

# category_summary.to_csv("Sales_By_Category.csv", index=False)

# # =====================================
# # 10. DISPLAY FINAL RESULTS
# # =====================================

# print("CLEANED SALES DATA")
# print(df)

# print("\nTOTAL SALES BY CITY")
# print(city_summary)

# print("\nTOTAL SALES BY PRODUCT CATEGORY")
# print(category_summary)

# print("\nAll CSV files exported successfully!")