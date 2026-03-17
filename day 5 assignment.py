# # creating dictionary
# users ={
#     "Anoj01": "anoj0021",
#     "bharat2": "bharat1",
#     "ramesh32": "rameshstha321",
#     "abina67": "abina112"
# }
# for i in users:
#     print(f"{i} : {users[i]}")

# #Run login 10 times
# for i in range(1,11):
#     print(f"\nLogin Attempt{i}")

#     username = input("Enter your Username:")
#     password = input("Enter your password:")

# if username in users and users[username]==password:
#     print("Login Successfully")
# else:
#     print("Invalid username or password")


#execute the calculator program 5 times using for loop
#Running calculator 5 times
for i in range(1,6):
    print(f"\n Calculation{i}")

    operator = input("Enter operator(+ for addition, - for subtraction, * for multiplication, / for division):")
    num1=float(input("enter first number:"))
    num2=float(input("enter second number:"))

    if operator == "+":
        print("Result:",num1+num2)
    elif operator == "-":
        print("Result:",num1-num2)
    elif operator == "*":
        print("Result:",num1*num2)
    elif operator == "/":
        if num2!= 0:
            print("Result:",num1/num2)
        else:
            print("Error!")
    else:
        print("Invalid operator")