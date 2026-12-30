class Person:
    def get_input(self):
        self.name = input("Enter your name: ")
        self.age = int(input("Enter your age: "))

class Employee(Person):
    def get_details(self):
        self.Emp_ID = input("Enter your Employee id: ")

    def display(self):
        print("\n======Employee Details========")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:",self.Emp_ID)
        print("================================")

s1 = Employee()
s1.get_input()
s1.get_details()
s1.display()
