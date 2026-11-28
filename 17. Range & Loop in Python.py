# Range() & Loop in Python

# print("\n 1) print 1 to 5")
# for i in range(1,10):
#   print(i)

# print("\n 2) Even numbers(0-18")
# for i in range(0,20,2):
#     print(i)

# print("\n 2) odd numbers(1-18")
# for i in range(1,18,2):
#     print(i)    

# print("\n 3) Countdown from 10 to 0")
# for i in range(10,0,-1):
#     print(i)

# print("\n 4) Loop through list using index")
# items = ["Pen","Book","Laptop"]
# for i in range(len(items)):
#     print(i,items[i])

# print("\n 5) Generate Employe IDs")
# for i in range(1,6):
#     print("EMP-",[i])

# print("\n 6) Create years list")
# years = []
# for y in range(2015,2026):
#     years.append(y)
#     print(years)

# print("\n7) Clean cities names using range")
# cities = ["  MUMbai  ","  DElhi "," PunE  "]
# for i in range(len(cities)):
#     cities[i] = cities[i].strip().title()
#     print(cities)

print("\n8) Extract last 4 digits from IDs")
ids = ["EMP_001122","EMP-223344","EMP-334455"]
for i in range(len(ids)):
    print("EMP-",ids[i][-4:])

for i in range(1,11):
    for j in range(1,2):
        print(f"i value :{i} j value : {j}")