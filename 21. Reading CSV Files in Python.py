# # Reading CSV file

import csv
# # Read entire csv
# with open('Day21_sales_data.csv',"r") as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)

# # Read with DictReader
# with open("Day21_sales_data.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#      print(row["Order_ID"],row["Customer_Name"],row["Payment_Type"])

# # Total sales
# total = 0
# with open("Day21_sales_data.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         total += int(row["Price"]) * int (row["Quantity"])
# print("Total Sales :",total)

# # Filter by city
# mumbai = []
# with open("Day21_sales_data.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         if row["City"] == "'Mumbai'":
#             mumbai.append(row)
# print(mumbai)