# Procedural Programming
# Code
# Functional Programming
# Use functions
# OOP ( Object Oriented Programming )
# Python is all about OOP
# It is just a new programming technique where classes and objects are used

# name = [1,2,3,4,5]
# print(type(name))

# EVerything defined in Python is a class and we use them by creating the object of a class

# Class is a blueprint where the structure of object is defined
# Steps to define a class (Syntax)
# class class_name:
#     class_attributes => Attributes => The variables defined inside the class
#     class_methods => Methods => The functions defined inside the class

class Dog:
    # A attribute should always be called from the object
    ears = 2 # Attributes
    legs = 4
    
    # Methods always contains a "self" parameter
    # Why self parameter?
    # self parameters always receives the object
    def eat(self): # Methods
        # A method should always be called from the object
        print(self)
        print("Dog is eating bone")
        
    def sound(self):
        print("The dog is barking")
        
# dog1 = Dog()
# print(dog1)
# dog1.eat() # Calling a method
# print(dog1.ears) # Calling a attribute
        
class Cat:
    ears = 2 # Attributes
    legs = 4
    
    # Methods always contains a "self" parameter
    def eat(self): # Methods
        print("Cat is eating milk")
        
    def sound(self):
        print("The sound of cat is meow")
        
cat1 = Cat()
cat1.sound()

cat2 = Cat()
cat2.sound()
    
dog1 = Dog()
print(dog1)
dog1.eat()
print()
print()
dog2 = Dog()
print(dog2)
dog2.eat()

del dog2.eat
# dog2.eat()
dog1.eat()

# Object is simply a instance of the class