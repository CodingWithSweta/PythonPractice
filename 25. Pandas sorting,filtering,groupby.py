# # ADVANCED PANDAS

# import pandas as pd

# # Load Cleaned employee data
# df = pd.read_csv("Day24_Employee_Data.csv")

# print("\n--- Data Loaded ---")
# print(df.head())

# # Employees from Mumbai

# print("\n--- Mumbai_Employee ---")
# df["City"] = df["City"].str.strip().str.title()
# mumbai_emp = df[df["City"] == "Mumbai"]
# print(mumbai_emp)

# # High salary employees

# print("\n--- High_Salary_Employee---")
# high_salary = df[df["Salary"] > 50000]
# print(high_salary) 

# # Multiple Conditions
# mumbai_high = df[(df["City"] == "Mumbai") & (df["Salary"] >= 50000)]
# print(mumbai_high)

# mumbai_delhi = df[(df["City"] == "Mumbai") | (df["City"] == "Delhi" )]
# print(mumbai_delhi)

# # Using isin()
# IT_and_Finance = df[df["Department"].isin(["IT","finance"])]
# print(IT_and_Finance)

# # Advance Sorting

# # Sort by salary descending

# df_sorted_salary = df.sort_values("Salary",ascending=False)
# print(df_sorted_salary)

# # Sort by Department then Salary

# df_sorted_multi = df.sort_values(["Department","Salary"],ascending=[True,False])
# print(df_sorted_multi)

# # GROUP BY OPERATIONS

# #  Average Salary by Department

# df ["Department"] = df["Department"].str.strip().str.title()
# avg_salary_dept = df.groupby("Department")["Salary"].mean()
# print(avg_salary_dept)

# # Total Salary by City

# df ["City"] = df["City"].str.strip().str.title()
# total_salary_city = df.groupby("City")["Salary"].sum()
# print(total_salary_city)

# # Employee Count by Department

# df ["Department"] = df["Department"].str.strip().str.title()
# count_dept = df.groupby("Department")["Employee_Id"].count()
# print(count_dept)

# # Multiple Aggregations

# salary_stats = df.groupby("Department")["Salary"].agg(["min","max","mean","count"])

# print("\nSalary_Stats:")
# print(salary_stats)

# # SORT GROUPBY RESULT

# sorted_avg_salary = avg_salary_dept.sort_values(ascending=False)
# print("\nDepartment by Avg Salary :")
# print(sorted_avg_salary)