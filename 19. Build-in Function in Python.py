 # Build-in Functions

# String Function
# text = "banana"
# print(text.count("a"))

# print("Hello.py".endswith(".py"))

# print("Sales_Report.csv".startswith("Sales"))

# print("123".isdigit())
# print("ABC".isalpha())
# print("A1B2".isalnum())

# print("Line1\nLine2\nLine3".splitlines())

# LIST Function
# shorting

# nums = [1,90,54,2,8,4]
# nums.sort()
# print(nums)

# fruits = ["Mango","Banana","Apple"]
# print(sorted(fruits))

# marks = [10,20,30]
# print(max(marks),min(marks),sum(marks))

# mylist = [1,2,3,1,2,1,9]
# print(mylist.count(1))
# print(mylist.index(2))

# merging in a
# a = [1,2,5]
# b = [3,4,6,7,4]
# a.extend(b)
# print(a)

# Number Function

# print(round(3.586,0))
# print(abs(-50))
# print(pow(10,3))
# print(divmod(10,4))

# Practical Example
# product = ["mobile","laptop","Tablet"]
# clean = [p.strip().title()for p in product]
# clean.sort()
# print(clean)

# emails = ["sweta@gmail.com","shubham@yahoo.com"]
# domains = [mail[mail.find("@")+1:] for mail in emails]
# print(domains)

# mobiles = ["8593468710","998AH56310","12345"]
# valid = [m for m in mobiles if m.isdigit() and len(m)==10]
# print (valid)