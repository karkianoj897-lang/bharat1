#update calculator progeam by error handling


try:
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
        print("Result:",num1/num2)
    else:
        print("Error!")
except ZeroDivisionError: 
    print("Error:Division by Zero is not allowed." )   