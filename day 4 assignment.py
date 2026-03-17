#Create a list of usernames, Input a username from the user and Check if the username is present in the list or not

#Creating a list of usernames
usernames = ["Ram", "Hari", "Shyam", "Ramesh", "Umesh"]

#Taking input from the user
user = input("Enter a username:")

if user in usernames:
    print("Username is in the list.")
else:
    print("Username is not in the list")


""" Create a dictionary of usernames and passwords, 
	extract all the usernames from the dictionary and
 	input username from the user and check if the
    username is present in the extracted list of 
    usernames"""

#creating dictionary
# credentials ={
#     "Anoj01": "anoj0021",
#     "bharat2": "bharat1",
#     "ramesh32": "rameshstha321",
#     "abina67": "abina112"
# }

# # #Extracting the list of usernames
# usernames = list(credentials.keys())
# print(usernames)

# user1 = input("Enter the username:")

# if user1 in usernames:
#      print("Username is present.")
# else:
#      print("Username is absent")


# Update the calculator program using IF…ELSE

#operator = input("Enter operator(+ for addition, - for subtraction, * for multiplication, / for division):")
# calculation = input("Enter 1 for addition, 2 for subtraction, 3 for multiplication, 4 for division):")

# num1=float(input("enter first number:"))
# num2=float(input("enter second number:"))

# if calculation == "1":
#     print("Result:",num1+num2)
# elif calculation == "2":
#     print("Result:",num1-num2)
# elif calculation == "3":
#     print("Result:",num1*num2)
# elif calculation == "4":
#     if num2!= 0:
#         print("Result:",num1/num2)
#     else:
#         print("Error!")
# else:
#     print("Invalid operator")


# #To find the greatest and smallest number using If...Else
# #Greatest
x = int(input("Enter the first number:"))
y = int(input("Enter the second number:"))
z = int(input("Enter the third number:"))

if x>y and y>z:
    print("The greatest number is",x)
elif y>z and z>x:
    print("The greatest number is",y)
else:
    print("The greatest number is",z)

# #smallest
# x = int(input("Enter the first number:"))
# y = int(input("Enter the second number:"))
# z = int(input("Enter the third number:"))

# if x<y and y<z:
#     print("The smallest number is",x)
# elif y<z and z<x:
#     print("The smallest number is",y)
# else:
#     print("The smallest number is",z)



# #Update the calculator programs using match
# operator = input("Enter operator(+ for addition, - for subtraction, * for multiplication, / for division):")

# num1=float(input("enter first number:"))
# num2=float(input("enter second number:"))

# match operator:
#     case "+":
#         print("Result:",num1+num2)
#     case "-":
#         print("Result:",num1-num2)
#     case "*":
#         print("Result:",num1*num2)
#     case "/":
#         if num2!= 0:
#           print("Result:",num1/num2)
#         else:
#             print("Error!")
#     case _:
#         print("Invalid operator")





