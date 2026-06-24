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

s = Student("rani", 20, 101)
s.display()

#2
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def show(self):
        print(self.brand, self.model)

c = Car("kia", "Corolla")
c.show()
#3
class Employee:
    def __init__(self, name):
        self.name = name

class Manager(Employee):
    def manage(self):
        print(f"{self.name} is managing the team.")

m = Manager("Ahmed")
m.manage()

#4
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()
d.sound()

#5
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

class SavingsAccount(BankAccount):
    def add_interest(self, rate):
        self.balance += self.balance * rate / 100

acc = SavingsAccount(1000)
acc.add_interest(5)
print(acc.balance)


#encapsulation exercise
#6
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def display(self):
        print(self.__name, self.__marks)

s = Student("darshu", 90)
s.display()

#7
class Employee:
    def __init__(self):
        self.__salary = 0

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary

    def get_salary(self):
        return self.__salary

e = Employee()
e.set_salary(50000)
print(e.get_salary())

#8
class BankAccount:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance

acc = BankAccount()
acc.deposit(1000)
acc.withdraw(300)
print(acc.get_balance())

#9
class MobilePhone:
    def __init__(self):
        self.__price = 0

    def set_price(self, price):
        self.__price = price

    def get_price(self):
        return self.__price

m = MobilePhone()
m.set_price(25000)
print(m.get_price())

#10
class ATM:
    def __init__(self, pin, balance):
        self.__pin = pin
        self.__balance = balance

    def check_balance(self, pin):
        if pin == self.__pin:
            return self.__balance
        return "Invalid PIN"

atm = ATM(1234, 5000)
print(atm.check_balance(1234))


#polymorphism exercise
#11
import math

class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r * self.r

print(Rectangle(5, 4).area())
print(Circle(3).area())

#12
class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bark")

class Cat(Animal):
    def sound(self):
        print("Meow ")

class Cow(Animal):
    def sound(self):
        print("Moo")

for animal in [Dog(), Cat(), Cow()]:
    animal.sound()
    
#13
class Payment:
    def make_payment(self):
        pass

class CreditCard(Payment):
    def make_payment(self):
        print("Paid using Credit Card")

class UPI(Payment):
    def make_payment(self):
        print("Paid using UPI")

class NetBanking(Payment):
    def make_payment(self):
        print("Paid using Net Banking")

UPI().make_payment()

#14
class Notification:
    def send_notification(self):
        pass

class Email(Notification):
    def send_notification(self):
        print("Email Sent")

class SMS(Notification):
    def send_notification(self):
        print("SMS Sent")

class WhatsApp(Notification):
    def send_notification(self):
        print("WhatsApp Message Sent")

Email().send_notification()

#15
class Employee:
    def calculate_bonus(self):
        pass

class Manager(Employee):
    def calculate_bonus(self):
        return 10000

class Developer(Employee):
    def calculate_bonus(self):
        return 7000

class Intern(Employee):
    def calculate_bonus(self):
        return 2000

employees = [Manager(), Developer(), Intern()]

for emp in employees:
    print(emp.calculate_bonus())



