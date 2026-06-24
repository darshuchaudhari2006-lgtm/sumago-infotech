#exception handling task
#basic level
#1
try:
    a=int(input("enter first no:"))
    b=int(input("enter second no:"))
    c=a/b
except zeroDivisionError:
    print("do not divided by zero")
else:
    print("division is :",c)
finally:
    print("always executed")
    
#2
try:
    no=int(input("enter an integer:"))
    print("number:",no)
except ValueError:
    print("invalid input")
else:
    print("integer is:",no)
finally:
    print("always executed")

#3
l={1,2,3,4,5,6,7,8,9,10}
try:
    index=int(input("enter index:"))
    print(l[index])
except IndexError:
    print("invalid index")
else:
    print("index is:",index)
finally:
    print("always executed")
    
#4
try:
    f=open("student.txt","r")
    print(f.read())
except FileNotFoundError:
    print("file not found")
else:
    print("file found is:",f)
finally:
    print("always executed")

#5
emp=(empn:"rani",empa:19)
try:
    key=int(input("enter emp id:"))
    print(emp[key])
except KeyError:
    print("id not found")
else:
    print("emp id is:",key)
finally:
    print("always executed")
    
#6
try:
    num=10
    text="hello"
    add=num+text
except TypeError:
    print("cannot add int and str")
else:
    print("add int and str:",add)
finally:
    print("always executed")
    
#8
try:
    a=int(input("enter value:"))
    no=float(a)
except ValueError:
    print("conversion failed")
else:
    print("float:",no)
finally:
    print("always executed")
    
#9
t={1,2,3,4,5,6,7,8,9,10}
try:
    i=int(input("enter index:"))
    print(l[i])
except IndexError:
    print("invalid index")
else:
    print("index is:",i)
finally:
    print("always executed")

#10
try:
    file = open("student.txt","r")
    line = file.readline()

    if line == "":
        raise Exception("File is empty")

except FileNotFoundError:
    print("File missing")

except Exception as e:
    print(e)

else:
    print("First line:", line)

finally:
    print("Completed")
    
#11
try:
    nums = list(map(int, input("Enter numbers: ").split()))
    largest = max(nums)

except ValueError:
    print("Invalid input")

else:
    print("Largest =", largest)

finally:
    print("Done")
    
#12
try:
    lst = [10,20,30,40,50]
    index = int(input("Enter index: "))
    lst.pop(index)

except IndexError:
    print("Invalid index")

else:
    print("Updated list =", lst)

finally:
    print("Program completed")
    
