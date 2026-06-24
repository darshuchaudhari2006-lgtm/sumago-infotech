#python classes
#student class
class Student: 
     def __init__(self):
         self.name="darshu"
         self.age=19
     def display(self):
         print("Student name is :"  ,self.name)
         print("Student age is :",self.age)

stud = Student()   
stud.display()

#employee class
class Employee:
    def __init__(self):
        self.id = 101
        self.name = "sam"
        self.salary = 90,000

    def show_details(self):
        print("Employee id is:", self.id)
        print("Employee name is:", self.name)
        print("Employee salary is:", self.salary)

emp = Employee()
emp.show_details()

#car class
class Car:
    def __init__(self):
        self.brand = "kia"
        self.model = 1923
        self.price = 17,00,000

    def display_car(self):
        print("car brand is:", self.brand)
        print("car model is:", self.model)
        print("car price is:", self.price)

c = Car()
c.display_car()

#book class
class Book:
    def __init__(self):
        self.title = "python"
        self.author = "abc"
        self.price = 690

    def book_info(self):
        print("book title is:", self.title)
        print("book author is:", self.author)
        print("book price is:", self.price)

b = Book()
b.book_info()

#rectangle class
class Rectangle:
    def __init__(self):
        self.length = 44
        self.width = 19

    def calculate_area(self):
        print("rectangle area is:", self.length * self.width)
        

r = Rectangle()
r.calculate_area()

#circle area
class Circle:
    def __init__(self):
        self.radius = 12
    
    def calculate_area(self):
        print("circle area is:",3.14 * self.radius)
        
c = Circle()
c.calculate_area()

#bank account class
class BankAccount:
    def __init__(self, account_no, holder_name, balance=0):
        self.account_no = account_no
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")



account = BankAccount("123456789", "Rahul Sharma", 5000)

account.check_balance()
account.deposit(2000)
account.withdraw(1500)
account.check_balance()

#product class
class Product:
    def __init__(self, pid, name, qty, price):
        self.pid = pid
        self.name = name
        self.qty = qty
        self.price = price

    def add_stock(self, q):
        self.qty += q

    def remove_stock(self, q):
        self.qty -= q

    def display_product(self):
        print(self.pid, self.name, self.qty, self.price)

p = Product(1, "Laptop", 10, 50000)
p.display_product()


# Mobile Class
class Mobile:
    def __init__(self):
        self.brand = "Samsung"
        self.model = "A54"
        self.ram = "8GB"
        self.price = 32,000
    def display_specs(self):
        print("mobile brand is:", self.brand)
        print("mobile model is:", self.model)
        print("mobile ram is:", self.ram)
        print("mobile price is:", self.price)
        
        
m = Mobile()
m.display_specs()


#  LibraryBook Class
class LibraryBook:
    def __init__(self):
        self.bid = 1
        self.title = "java"
        self.author = "xyz"
        self.copies = 8

    def issue_book(self):
        self.copies -= 1

    def return_book(self):
        self.copies += 1

    def display_details(self):
        print("book bid is:",self.bid)
        print("book title is:", self.title)
        print("book author is:", self.author)
        print("book copies is:", self.copies)
        
l = LibraryBook()
l.issue_book()
l.display_details()