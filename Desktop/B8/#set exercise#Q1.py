#set exercise#Q1

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.symmetric_difference(B))

#Q2

numbers = [10, 20, 30, 10, 20, 40, 50]

unique_numbers = set(numbers)
print(unique_numbers)

#Q3
python_students = {"Amit", "Riya", "Neha", "Rahul"}
java_students = {"Neha", "Rahul", "Priya"}

common = python_students.intersection(java_students)
print("Common Students:", common)

#Q4
A = {1, 2}
B = {1, 2, 3, 4, 5}

print(A.issubset(B))

#Q5
A = {1, 2, 3, 4, 5}
B = {2, 3}

print(A.issuperset(B))

#Q6
visitors = ["Amit", "Riya", "Amit", "Neha", "Riya"]

unique_visitors = set(visitors)
print("Unique Visitors:", unique_visitors)

#Q7
emp1 = {"Python", "Java", "SQL"}
emp2 = {"Python", "C++", "SQL"}

common_skills = emp1.intersection(emp2)
print("Common Skills:", common_skills)

#Q8
store1 = {"Milk", "Bread", "Butter"}
store2 = {"Bread", "Eggs", "Butter"}

print(store1.symmetric_difference(store2))

#Q9
day1 = {"Amit", "Riya", "Neha"}
day2 = {"Riya", "Neha", "Rahul"}

present_both_days = day1.intersection(day2)
print("Present on Both Days:", present_both_days)

#Q10
sentence = "Python is easy and Python is powerful"

words = set(sentence.split())
print(words)