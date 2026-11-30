#  NumPy Arrayn & Data Cleanig

# import numpy as np

# print("== Creating Array==")
# arr = np.array([10,20,30,40,50,60,70])
# print(arr)

# print("== Indexing & Slicing ==")
# print(arr[1])
# print(arr[0:3])

# print("\n== Vectorized Operations ==")
# print(arr + 10)
# print(arr * 2)
# print(arr / 2)
# print(arr % 2==0)
# print(arr ** 2)

# print("\n== NumPy Functions ==")
# print(arr.sum())
# print(arr.mean())
# print(arr.min(),arr.max())

# print("\n== Data Cleaning Examples ==")
# data =np.array([10,20,-40,80,60,-90,0])
# clean = data[data >=0]
# print("Cleaned:",clean)

# # Replacing Average of non negative value
# marks = np.array([96,80,-1,78,69,-1])
# marks[marks == -1]=marks[marks != -1].mean()
# print("Filled Missing :", marks)

# cities = np.array(["  MumBai ","  PUNE  ","   DElhi  ","  muMBAi  "])
# cities = np.char.strip(cities)
# cities = np.char.title(cities)
# print(cities)

# print("== Create Array with Range ==")
# arr = np.arange(1,11)
# print(arr)

# print("== Random Array ==")
# rand = np.random.randint(10,100,2)
# print(rand)