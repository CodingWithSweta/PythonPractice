# Srring Methods (Very Important)

text1 = "     Hello Python Learners     "

# Removes Spaces
# print("original text :",text1)
# print("remove space:",text1.strip())

# Convert to Capital Latters
# print("capital latters:",text1.upper())
# print("capital latters:",text1.upper().strip())


#Convert to proper case
# print("proper latters:",text1.title().strip())

#Convert to lower case
# print("lower latters:",text1.lower().strip())

# Replace 
# print("Replace Python with SQL:",text1.replace("Python","SQL").strip())

# Count occurrance of a latter of word
# print("count of o:",text1.count("o"))

# check if text start with something
# print("start with Hello:",text1.strip().startswith("Hello"))

# Check if only numbers are presents in data
# mobile = "974842836"
# print("Is numeric :",mobile.isnumeric())

msg="Welcome to Python Course"

# Split sring into list of words
word=msg.split()
print("word list:",word)

# Join back with hyphen
joined_text="-".join(word)
print("joined text:",joined_text)

#find position of latter
print("index of P:",msg.find("P"))

# email="student@example.com"
# domain=email[email.find("@")+1:]
# print("Domain:",domain)

# Advance Example: Clean Price(Remove Special Characters)
#Example: "Price:$3500/-"
price_text = "Price:$3500/-"
clean_price = price_text.replace("price","") \
                        .replace("$","") \
                        .replace("/-","")\
                        .strip()
print("Clean Price:", clean_price)
                        