# While Loop
 
# # 1. Basic While Loop
# i=1
# while i<=10:
#     print(i)
#     i +=1

# # 2. Countdown
# n=5
# while n >=0:
#     print(n)
#     n-=1

# # 3. Ask user until valid input
# num = ""
# while not num.isnumeric():
#     num = input("Enter any number :")
#     print("Please enter only number :")
# print("Number accepted.", num)

# # 4. Loop through list using while
# items = ["Apple","Banana","Orange","Rose"]
# i = 0
# while i < len(items):
#     print(items[i])
#     i +=1

# # 5. Using break
# x=1
# while x <=10:
#     print(x)
#     if x == 5:
#         break
#     x += 1 

# # 6. Using continue
# y = 0
# while y < 10:
#     y +=1
#     if y % 2 == 1:
#         continue
#     print(y)

# # 7.Password system (Advance)
# password = ""
# attempts = 0
# while password != "admin123" and attempts < 3 :
#     password = input("Enter your password :")
#     attempts += 1
#     if password =="admin123" :
#         print("Login Successful")
#     else:
#          print("Wrong Password. Try Again, Attept Count :", attempts)
#     if attempts == 3:
#         print("3 Attempt Expired")

