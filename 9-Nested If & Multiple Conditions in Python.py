#Nested If & Multiple Conditions


# print("Check Your Elligibility")

# age = int(input("Enter Your Age :"))

# if age>=18:
#     id_no=int(input("Enter your id_no :"))
#     if id_no == 1722:
#         print("you can enter")
#     else:
#         print("Wrong id number")
# else:
#     print("You are underage")


# Multiple conditions (and)
# age = int(input("Enter your age :"))
# residence = input("Are you indian ? :")

# if age >= 18 and residence.lower()=="yes":
#     print("Elligible to drive")
# else:
#     print("Not elligible to drive")


# Multiple conditions (Or)
age = int(input("Enter your age :"))
residence = input("Are you indian ? :")

if age >= 18 or residence.lower()=="yes":
    print("Elligible to drive")
else:
    print("Not elligible to drive")