class Student:
    def __init__(self):
        self.__name = input("Enter your name: ")
        self.__age = int(input("Enter your age: "))
        self.__department = input("Enter your department: ")

    def display(self):
        print("\nStudent Details")
        print("Name:", self.__name)
        print("Age:", self.__age)
        print("Department:", self.__department)

s1 = Student()
s1.display()
