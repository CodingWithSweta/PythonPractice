# Python AI-Enabled


# import pandas as pd

# # 1. Read CSV file
# df = pd.read_csv("Day24_Employee_Data.csv")


# # 2. Clean Employee Names and Cities
# df["Employee_Name"] = df["Employee_Name"].str.strip().str.title()
# df["City"] = df["City"].str.strip().str.title()
# print(df.head())

# # 3. Remove Duplicate Records
# df = df.drop_duplicates(subset=["Employee_Id"],keep="first")
# print(df)


# 4. Add Experience Column
# current_year = 2026
# df["Experience"] = current_year - df["Joining_Year"]
# print(df)

# # 5. Display Cleaned Data
# print(df)

# # 6. Save Cleaned Data
# df.to_csv("Cleaned_Employee_Data.csv", index=False)
