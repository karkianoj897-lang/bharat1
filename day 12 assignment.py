#TAsk: Create a class Student and store at leat details of 5 students and print their details
# use class attribute and object attribute 

class Student:
    college_name = "Tri-Chandra Multiple Campus"

    def __init__(self, name, gender, age, roll):
        self.name = name
        self.gender = gender
        self.age = age
        self.roll = roll

    def print_std(self):
        print("Name:", self.name)
        print("Gender:", self.gender)
        print("Age:", self.age)
        print("Roll:", self.roll)
        print("College:", Student.college_name)
        print("---------------------")


students_list = []   # list to store student objects

try:
    choice = int(input("Enter number of students: "))

    for i in range(choice):
        print(f"\nEnter details of Student {i+1}")
        name = input("Enter name: ")
        gender = input("Enter gender: ")
        age = int(input("Enter age: "))
        roll = int(input("Enter roll number: "))

        student_obj = Student(name, gender, age, roll)
        students_list.append(student_obj)

except ValueError:
    print("Error: Please enter valid numbers for age and roll.")

print("\nStudent Details")
for std in students_list:
    std.print_std()

