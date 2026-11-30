# File Handling (Text Files)

# # 1) Reading full file
# with open("sample.txt","r") as f:
#     print(f.read())

# # 2) Reading line by line
# with open("sample.txt","r") as f:
#     for line in f:
#         print(line.strip().title())

# # 3) Writing (Overwrite)
# with open("notes.txt","w") as f:
#     f.write("Day-20,File Handling.\n")
#     f.write("Learning read and write.\n")

# # 4) Appending
# with open("notes.txt","a") as f:
#     f.write("Appending new list.\n")

# # 5) Cleaning data in file
# cleaned = []
# with open("sample.txt","r") as f:
#     for line in f:
#         cleaned.append(line.strip().title())
# with open("Cleaned_Output.txt","w") as f:
#     for city in cleaned:
#         f.write(city + "\n")

# with open("Cleaned_Output.txt","a") as f:
#     f.write("Learning Python with.\n")

# 6) Counting Lines
count = 0
with open("Sample.txt","r") as f:
    for _ in f:
        count +=1
print("Total_line:",count)
