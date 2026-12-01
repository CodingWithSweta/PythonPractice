df ["City"] = df["City"].str.strip().str.title()
total_salary_city = df.groupby("Department")["Salary"].mean()
print(total_salary_city)