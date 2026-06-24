#inheritance, encapsulution and polymorphism
# #inheritance exercise
#1
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    def display(self):
        print(self.name, self.age, self.roll_no)

s = Student("Ali", 20, 101)
s.display()





