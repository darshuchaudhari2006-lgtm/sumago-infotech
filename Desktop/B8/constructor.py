class Employee: #default
    def __init__(self):
        self.name="darshu"
        self.salary=300000
    def Display(self):
        print("Employee name is :"  ,self.name)
        print("Employee salary is :",self.salary)

emp=Employee()
emp.Display()


class Student: #default
     def __init__(self):
         self.name="darshu"
         self.age=19
     def display(self):
         print("Student name is :"  ,self.name)
         print("Student age is :",self.age)

stud = Student()   # create object
stud.display()


#parameterised constructor


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee name is:", self.name)
        print("Employee salary is:", self.salary)

emp = Employee("darshu", 70000)
emp.display()

