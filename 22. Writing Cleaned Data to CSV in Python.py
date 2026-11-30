# Writing Cleaned data ti csv

# Clean Customer Names(strip + title)

import csv

# cleaned_rows = []
# with open("Day22_raw_data.csv","r") as f:
#     reader = csv.DictReader(f)

#     for row in reader:
#         row["Customer_Name"] = row["Customer_Name"].strip().title()
#         cleaned_rows.append(row)
# # print(cleaned_rows)  

# with open("cleaned_customer.csv","w",newline="") as f:
#     writer = csv.DictWriter(f,fieldnames=reader.fieldnames)
#     writer.writeheader()
#     writer.writerows(cleaned_rows)

# print("Cleaned CSV Created : cleaned_customer.csv")

# cleaned_rows = []
# with open("Day21_sales_data.csv","r") as f:
#     reader = csv.DictReader(f)

#     for row in reader:
#         row["Customer_Name"].strip().title()
#         cleaned_rows.append(row)

# with open("cleaned_customer.csv","w",newline="") as f:
#     writer = csv.DictWriter(f,fieldnames=reader.fieldnames)
#     writer.writeheader()
#     writer.writerows(cleaned_rows)

# print("Cleaned CSV created : cleaned_customers.csv")

# mapping = {
#     "mombai":"Mumbai",
#     "delhii":"Delhi",
#     "pune":"Pune"
# }
# output =[]
# with open("day21_sales_data.csv") as f:
#     reader = csv.DictReader(f)

#     for row in reader:
#         c = row["City"].strip().title()
#         row["City"]=mapping.get(c.lower(),c)
#         output.append(row)

# with open("cleaned_city.csv","w",newline="") as f:
#     writer = csv.DictWriter(f,fieldnames=reader.fieldnames)
#     writer.writeheader()
#     writer.writerows(output)
# print("Cleaned_City CSV created : cleaned_city.csv")