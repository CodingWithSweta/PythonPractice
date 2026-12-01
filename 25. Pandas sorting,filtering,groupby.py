# # ADVANCED PANDAS

import pandas as pd

# Load Cleaned employee data
df = pd.read_csv("Day24_Employee_Data.csv")

print("\n--- Data Loaded ---")
print(df.head())

# Employees from Mumbai

print("\n--- Mumbai_Employee ---")
df["City"] = df["City"].str.strip().str.title()
mumbai_emp = df[df["City"] == "Mumbai"]
print(mumbai_emp)

# High salary employees

print("\n--- High_Salary_Employee---")
high_salary = df[df["Salary"] > 50000]
print(high_salary) 