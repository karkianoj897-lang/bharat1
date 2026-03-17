#List Data Type
#List is defined by using square brackets[
list1=[1,2,3,4,5,["supriya"]]

print(list1)

print(type(list1))
print(list1[2])
print(list1[5])
#Tuple is wrapped with ()
#Tuple is group data type but is immutable
tuple1=(1,2.5,"3",4,5,["supriya"],8,10)
print(tuple1[6])
print(tuple1[3::7])

print(tuple1[2:])
print(tuple1[3:7:2])
print(6 in tuple1)
set1={"supriya",4,5,7,"shah","shah"}
print(set1)
print(set1)
user=input("Enter your username:")
usernames=["shah"]
#print("Registration successful")
#usernames.append(user)
user_login=input("Enter your username:")
if user_login in usernames:
    print("login successful")
else:
    print("login failed")





