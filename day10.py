# Error handling

# Update calculator program by error handling
 
try:
    num1 = int(input("enter your first number:"))
    num2 = int(input("enter yor second number:"))
    choice = input("enter 1 for addition, 2 for subtraction, 3 for multiplication, 4 for division:")
    if choice == "1":
        print("Result =", num1 + num2)
    elif choice == "2":
        print("Result =", num1 - num2)
    elif choice == "3": 
        print("Result =", num1 * num2) 
    elif choice == "4":
        print("Result =", num1 / num2) 
    else:
        print("Invalid program.")
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("num2 cannot be zero.")                    


        







               

