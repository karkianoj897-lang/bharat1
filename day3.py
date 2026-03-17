# List Data Type
# List is a mutable data type in Python, which means you can change its content 
# List is a group data 
# Anything can be stored in a list
# Int, float, string, boolean, list
# List is defined by using square brackets []

abc = [1, 2.5, "3", 4, 5, [6, 7, ["Ujjwal",1,2],5,5,12,"jksajkas"], True, (1, 2, 3), {1,2,3,"ujjwal"}]
# print(abc)
# print(type(abc))
# print("Ujjwal")
# abc.append("Neupane")
# print(abc)
# Nested List => A list that contains another list is called a nested list

# INdexing and SLicing in list

# print(abc[5])

# another_list = abc[5]
# print(another_list[2])


# # Tuples
# # Tuple is a group data type but it is immutable
# # Tuple is wrapped with parenthesis ()

# tuple1 = (1, 2.5, "3", 4, 5, [6, 7, ["Ujjwal",1,2],5,5,12,"jksajkas"], True, (1, 2, 3), {1,2,3,"ujjwal"})

# # Nested Tuple => A tuple that contains another tuple is called a nested tuple
# # Indexing and slicing is same as list and string
# print(tuple1[-1])


# print(tuple1[2:10])
# print(6 in tuple1)


# # Set
# # Set is a group data type but it is unordered and unindexed
# # set1 = {1, 2.5, "3", 4, 5, [6, 7, ["Ujjwal",1,2],5,5,12,"jksajkas"], True, (1, 2, 3), {1,2,3,"ujjwal"}}
# set1 = {"Neupane",1,2,4,"Ujjwal", "Neupane"}
# print(set1)

# # Dictionary => A dictionary is a group data type that is unordered, mutable and indexed
# # Dictionary always comes in key:value pair
# # Dictionary is defined by using curly braces {}
# dict1 = {
#     "name": "Ujjwal Neupane",
#     "age": 22,
#     "address": "Kathmandu, Nepal",
#     "phone": 1234567890,
#     "email": "ujjwal.neupane@example.com",
#     "list": [1, 2, 3],
#     "tuple": (1, 2, 3),
#     "set": {1, 2, 3},
#     "dictionary": {"key1": "value1", "key2": "value2"}
# }

# print(dict1)
# print(type(dict1))

# # print(dict1.values())

# print(dict1.get("age"))
# print(dict1["email"])


# Login system with existing list of usernames
# usernames = ["ujjwal", "neupane", "admin", "user1", "user2"]

# user = input("Enter your username: ")

# if else
# Data keyword => if condition is true then execute the block of code under if condition otherwise execute the block of code under else condition
# if condition:
#     # block of code to be executed if condition is true
# else:
#     # block of code to be executed if condition is false

# if user in usernames:
#     print("Login Successful")
# else:
#     print("Login Failed")
    
# Take username input from user and append it to the list of usernames

user = input("Enter your username: ")
usernames = []
print("Registration Successful")
usernames.append(user)
user_login = input("Enter your username: ")
if user_login in usernames:
    print("Login Successful")
else:
    print("Login Failed")