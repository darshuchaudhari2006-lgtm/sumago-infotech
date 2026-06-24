#exception handling

try:
    a = 10
    b = "sumago"
    c = a + b
except TypeError:
    print("Do not add int and string")
    
try:
    a=int(input("enter first no:"))
    b=int(input("enter second no:"))
    c=a/b
except zeroDivisionError:
    print("do not divided by zero")
    
except valueEEor:
    print("do not enter  symbol, charcter")
    
#index error
try:
    l={1, 2, 3, 4}
    print(l[5])
except IndexError:
    print("5 in index is not available")
#key error
try:
    stud={"name":"darshu","age":19}
    print(stud("city"))
except KeyError:
    print("stud is not defined city")

