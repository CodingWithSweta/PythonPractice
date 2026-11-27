# For-loop

# 1. BAsic Loop
# for i in range(1,11) :
#     print(i)

# # 2. Print characters
# word = "Python"
# for alphabet in word :
#     print(alphabet)

# word2 ="SQL"
# for j in range(1,10) :
#     print(word2)

# # 3. Loop through list
# item = ["pen" , "copy" , "book"]
# for item in item :
#     print(item)

# # 4. Even number
# for n in range(0,21,2) :
#     print(n)

# # 5. odd number
# for n in range(1,21,2):
#     print(n)

# # 6. Total calculation
# marks =[78,57,99,81,63,60,79]
# total = 0
# for m in marks :
#     total += m
#     print("total :" , total)

# # 7. Clean city names
# cities = ["   MumBai  ", "DELhi    ",  "   RaNchi ",  "   HAJIpur  "]
# cleaned = []
# for c in cities :
#     cleaned.append(c.strip().title())
# print(cleaned)

# # 8. Loop with IF condition
# nums = [5, 9, 22, 10, 15, 26, 1, 8]
# for n in nums :
#     if n > 10:
#         print(n, "Is greater than 10")
#     else:
#         print(n, " Is not greater than 10")

# # 9. Loop with odd and even number
# nums = [5, 9, 22, 10, 15, 26, 1, 8]
# for n in nums :
#     if n % 2==0:
#         print(n, "- Even Number")
#     else:
#         print(n, "- Odd Number")       

# 10. Extract last digits from IDs
ids = ["EMI-0035485", "WKP-93768590"]
for last4 in ids:
    print(last4[-4:])
