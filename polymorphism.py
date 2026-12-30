class Person:
    def get_details(self):
        self.name = input("Enter student name: ")
        self.age = int(input("Enter student age: "))
        
class Student(Person):
    def get_details(self):
        super().get_details()
        self.department = input("Enter student department: ")
        print("\nStudent Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)

class parents(Person):
    def get_details(self):
        super().get_details()
        self.name1=input("Enter parents name: ")
        self.age1=input("Enter parents age: ")
        self.number = input("Enter phone number: ")
        print("\nparents  Details")
        print("Name:", self.name1)
        print("Age:", self.age1)
        print("phone number:", self.number)

s1 = Student()
t1 = parents()
s1.get_details()
t1.get_details()
