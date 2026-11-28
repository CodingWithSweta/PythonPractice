#  Dictionaries in Python

students = {"name":"Sweta","age":28,"city":"Hajipur"}
# print(students)

# Accessing values
# print(students["name"])
# print(students["age"])

# Adding and Updating
# students ["marks"] = 85
# students ["city"] = "Bangluru"
# print(students)

# # Removing 
# students.pop("age")
# print(students)

# Dictionary methods
# print(students.keys())
# print(students.values())
# print(students.items())
# print(students.get("name"))

# Looping 
# for k in students :
#     print(k, students[k])

# Nested dictionary
# employes = {
#     "E101":{"name":"Sweta","age":28,"city":"Hajipur"},
#     "E102":{"name":"Raj","age":30,"city":"Delhi"}
# }
# print(employes["E101"]["name"])

# employe = {"name":"Sweta", "age": 50, "state":"Bihar"}
# print(employe["name"])

# Mapping wrong -> correct
mapper = {
    "mombai" : "mumbai", 
    "kolkatta" : "kolkata"
}
print(mapper["mombai"])