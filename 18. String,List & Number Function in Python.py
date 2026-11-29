# String, List & Number Function in Python

# def greet():
#     print("Hello Python Learners")
#     print("Learning Function")

# greet()

# def welcome(name):
#     print("welcome",name)

# welcome("sweta")

# def add(a,b):
#     print("a+b :", a+b)
#     print("a-b :",a-b)
#     print("a*b :",a*b)
#     print("a/b :", a/b)
     
# add(30,50)

# def add(a,b):
#     return a + b

# sum =  add(30,50)
# print(sum)   

# def add(a,b):
#     return a + b

# def multiple(x):
#     return x*2

# result = multiple(add(10,30))
# print(result)

# def clean_text(value):
#     return value.strip().title()

# output = clean_text("    MUMbai   ")
# print(output)

# def fix_city(city):
#     city = city.lower().strip()
#     city = city.replace("mombai","mumbai")
#     city = city.replace("kolkaata","kolkata")
#     return city.title()

# print(fix_city("kolkaata"))  


# def get_year(code):
#     return code[-4:]

# print(get_year("Laptop-2026"))

# def is_valid_email(email):
#     return "@" in email and "." in email

# print(is_valid_email("rajkumari@email.com"))

# def total_salary(salary,bonus):
#     return salary + bonus

# print(total_salary(50000,5000))

# def status(num):
#     return min(num),max(num),sum(num)/len(num)

# print(status([10,20,30]))

# def clean_list(values):
#     cleaned = []
#     for v in values:
#         cleaned.append(v.strip().title())
#     return cleaned

# print(clean_list(["Delhi","MUMBaI","PUne"]))