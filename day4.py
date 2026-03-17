
# # if statement
# # elif ladder for multiple condition
# # nested if
# # match in python

# #list of user name 
# dict1= {"user1":"user1@12",
#         "user2":"user2@12",
#         "piyush":"piyush@12",
#         "random":"random@12"
# }
# username=dict1.keys()
# name=input("enter a name ")
# if name not in username:
#     print("not present ")
# else:
#     print("it is present")
    
    
    
 # calculator program using if else   
condition=int(input("enter  1 for addition , 2 for subtraction, 3 for multiplication and 4 for division "))
if condition ==1:
    num1=int(input("enter first number"))
    num2=int(input("enter second number"))
    print("addition:", num1+num2)
    
elif condition==2:
    num1=int(input("enter first number"))
    num2=int(input("enter second number"))
    print("subtraction:", num1-num2)
    
elif condition ==3:
    num1=int(input("enter first number"))
    num2=int(input("enter second number"))
    print("multiplication:", num1*num2)
    
elif condition ==4:
    num1=int(input("enter first number"))
    num2=int(input("enter second number"))
    print("division:", num1/num2)
    
else:
    print("invalid")
    
    
    

# # to find greatest
# a= int (input("enter first number "))
# b= int(input("enter second number "))
# c= int(input("enter third number"))
# if a>b and a>c:
#     print ("the greatest is:",a)
# elif b>a and b>c:
#     print("the greatest is :",b)
# else:
#     print("the greatest is :",c)
    
    
    
    
    
# # to find smallest
# a= int (input("enter first number "))
# b= int(input("enter second number "))
# c= int(input("enter third number"))
# if a<b and a<c:
#     print ("the smallest is:",a)
# elif b<a and b<c:
#     print("the smallest is :",b)
# else:
#     print("the smallest is :",c)
    
    
    
    
    
# # calculator program using match 
# condition=int(input("enter  1 for addition , 2 for subtraction, 3 for multiplication and 4 for division "))
# match condition:
#     case 1:
#         num1=int(input("enter first number"))
#         num2=int(input("enter second number"))
#         print("addition:", num1+num2)
        
#     case 2:
#         num1=int(input("enter first number"))
#         num2=int(input("enter second number"))
#         print("subtraction:", num1-num2)
        
#     case 3:
#         num1=int(input("enter first number"))
#         num2=int(input("enter second number"))
#         print("multiplication:", num1*num2)
        
#     case 4:
#         num1=int(input("enter first number"))
#         num2=int(input("enter second number"))
#         print("division:", num1/num2)
        
#     case _:
#         print("invalid condition")