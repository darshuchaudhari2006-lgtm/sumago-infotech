#tuple

#Q1
t = (10,20,30,40,50)
print(t)

#Q2
t = (10,20,30,40,50)
print("First:"t[0])
print("Last:"t[-1])

#Q3
t = (10,20,30,40,50)
print(t.count(10))

#Q4
t = (1,2,3,4,5)
print(len(t))

#Q5
t = (5,10,15)
list = list(t)
list.append(40)
print(list)

#Q6
t = (10,3,5,14,12)
print("MAx:",max(t))
print("Min:",min(t))

#Q7
t = (1,2,3,4,5,)
print(sum(t))


#Q8
t = (10,20,30,40,50)

if 30 in t:
    print("element found")
else:
    print("Element not found")


#Q9
t = (1,2,3)
a,b,c = t
print(a)
print(b)
print(c)