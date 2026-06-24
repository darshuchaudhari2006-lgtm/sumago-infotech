#Dictonary
#1.
person = {"Name": "John","Age": 25,"City": "Mumbai"}

print(person)


#2.
student = { "Name": "Amit","Course": "Python"}

print(student["Name"])
print(student["Course"])


#3.

student = {"Name": "Ram", "Age": 20}
student["email"] = "ram@gmail.com"

print(student)


#4. 
student = {"Name": "Amit", "Age": 20}
student["Age"] = 21

print(student)


#5. 
student = { "Name": "Amit","course": "Python","Age": 20}
student.pop("course")

print(student)


#6.
data = {"a": 1, "b": 2, "c": 3}
print(len(data))



#7.
employee = {"name": "Rahul","salary": 50000}
if "salary" in employee:
    print("Salary exists")
else:
    print("Salary not found")



#8.
data = {"a": 1, "b": 2, "c": 3}
for key in data.keys():
    print(key)


#9. 
data = {"a": 1, "b": 2, "c": 3}
for value in data.values():
    print(value)


#10. 
data = {"Name": "John", "Age": 25, "City": "Mumbai"}
for key, value in data.items():
    print(key, ":", value)


#11.
numbers = [1, 2, 2, 3, 1, 4, 2]
freq = {}
for num in numbers:
    freq[num] = freq.get(num, 0) + 1

print(freq)


#12.
marks = {"Amit": 85,"Rahul": 92,"Priya": 78,"Neha": 95}
highest = max(marks, key=marks.get)
lowest = min(marks, key=marks.get)

print("Highest:", highest, marks[highest])
print("Lowest:", lowest, marks[lowest])


#13.
products = {"Pen": 10,"Book": 50,"Bag": 500}
total = sum(products.values())

print("Total Price =", total)



#14.
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}

print(merged)


#15. 
squares = {x: x**2 for x in range(1, 11)}
print(squares)


#16. 
text = "python"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)



#17. 
data = {"a": 1,"b": 2, "c": 3}
inverted = {value: key for key, value in data.items()}

print(inverted)



#18. 
employee = {"id": 101,"name": "Amit","department": "IT","salary": 50000}
for key, value in employee.items():
    print(key, ":", value)