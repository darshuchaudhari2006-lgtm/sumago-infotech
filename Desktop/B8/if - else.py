#if - else
#beginner level

#Q1
num = int(input("Enter a number: "))

if num >= 0:
    print("Positive Number")
else:
    print("Negative Number")



#Q2

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


#Q3

num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible by 5")


#Q4

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")


 #Q5

   
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Greater Number =", a)
else:
    print("Greater Number =", b)


#Q6


num = int(input("Enter a number: "))

if num == 0:
    print("Number is Zero")
else:
    print("Number is Not Zero")

#Q7


year = int(input("Enter a year: "))

if year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")

#Q8

ch = input("Enter a character: ")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")

#Q9    

num = int(input("Enter a number: "))

if num % 2 == 0 and num % 3 == 0:
    print("Divisible by 2 and 3")
else:
    print("Not Divisible by 2 and 3")


#Q10

num = int(input("Enter a number: "))

if num % 10 == 0:
    print("Multiple of 10")
else:
    print("Not a Multiple of 10") 


 #intermediate ;evel

#Q1

num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

#Q2    

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest Number =", a)
elif b >= a and b >= c:
    print("Largest Number =", b)
else:
    print("Largest Number =", c)

#Q3    

marks = int(input("Enter Marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

 #Q4   

units = int(input("Enter Units: "))

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = units * 3
else:
    bill = units * 5

print("Electricity Bill =", bill)

#Q5

ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special Symbol")

#Q6    

a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))

if a + b + c == 180:
    print("Valid Triangle")
else:
    print("Invalid Triangle")

#Q7    

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")

#Q8    

num = int(input("Enter a number: "))

if num % 2 == 0 and num % 3 == 0:
    print("Divisible by Both 2 and 3")
elif num % 2 == 0:
    print("Divisible by 2 Only")
elif num % 3 == 0:
    print("Divisible by 3 Only")
else:
    print("Not Divisible by 2 or 3")

#Q9    

salary = float(input("Enter Salary: "))
years = int(input("Enter Years of Service: "))

if years >= 5:
    bonus = salary * 0.10
else:
    bonus = salary * 0.05

print("Bonus =", bonus)

#Q10

cp = float(input("Enter Cost Price: "))
sp = float(input("Enter Selling Price: "))

if sp > cp:
    print("Profit =", sp - cp)
elif cp > sp:
    print("Loss =", cp - sp)
else:
    print("No Profit No Loss")