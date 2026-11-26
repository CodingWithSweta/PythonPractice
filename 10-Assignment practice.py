# Assignment set1 - multi-level verification system

# Security_code = input("Enter your security code: ")
# if Security_code == "5566":
#     department=input("Enter your department: ")
#     if (department == "finance" or department == "Finance"):
#         access_level=int(input("Enter your access level: "))
#         if access_level>=5:
#             print("Access granted: Welcome to meeting room.")
#         else:
#             print("Insufficient access level.")
#     else:
#         print("Access denied.")
# else:
#     print("Invalid security code.")


# Assignment set2.
registration_number = input("Enter your registration number :")
if registration_number == "1221" :
   exam_subject = input("Enter your exam subject :")
   if exam_subject.lower() == "python" : 
      password = input("Enter your password :")
      if password == "8888" :
          print("Login successful! Start your exam. ")
      else:
          print("Wrong password.")
   else:
       print("Subject not available.")
else:
    print("Registration failed.") 