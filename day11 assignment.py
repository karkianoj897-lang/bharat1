# Create object, Print it and call attributes and methods from the object of the given classs
# class Cat:
#     ears = 2 # Attributes
#     legs = 4
    
#     # Methods always contains a "self" parameter
#     def eat(self): # Methods
#         print("Cat is eating meat.")
        
#     def sound(self):
#         print("The cat  meow")

class Cat:
    ears = 2 # Attributes
    legs = 4
    
    # Methods always contains a "self" parameter
    def eat(self): # Methods
        print("Cat is eating meat.")
        
    def sound(self):
        print("The cat meow")

#creating object
Cat1 = Cat() 
print(Cat1)

#accesssing attributes
print("Ears:",Cat1.ears)
print("Legs:",Cat1.legs)

#Calling method
Cat1.eat()
Cat1.sound()


