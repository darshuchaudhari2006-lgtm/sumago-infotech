# inheritance=used for code reusability
class Animal:
    def __init__(self):
        self.name = ""

    def show(self):
        print(f"Animal name is {self.name}")

class Cat(Animal):  # Single inheritance
    def make_sound(self):
        return "Cat makes sound like meow!!"

c = Cat()
c.name = "Cat"

print(c.name)
print(c.make_sound())
c.show()

# multiple inheritance
class father:
    def __init__(self):
        self.fname=" XYZ"

    def father(self):
        print(f"Father name is {self.fname}")

    
class mother:
    def __init__(self):
        self.mname=" ABC"

    def mother(self):
        print(f"mother name is {self.mname}")

class child(father,mother):
    def __init__(self):
        father.__init__(self)
        mother.__init__(self)
        self.cname=" PQR "

    def child(self):
        print(f"child name is {self.cname}")

c=child()
c.father()
c.mother()
c.child()

# multilevel inheritance


class Grandfather:
    def __init__(self):
        self.gname = "XYZ"

    def show_grandfather(self):
        print(f"Grandfather name is {self.gname}")


class Father(Grandfather):
    def __init__(self):
        super().__init__()
        self.fname = "ABC"

    def show_father(self):
        print(f"Father name is {self.fname}")


class Child(Father):
    def __init__(self):
        super().__init__()
        self.cname = "PQR"

    def show_child(self):
        print(f"Child name is {self.cname}")


obj = Child()

obj.show_grandfather()
obj.show_father()
obj.show_child()

#hybrid

class student1(school):
    def_show1(self)
    print("this is student first method")
    
class student2(school):
    def_show2(self)
    print("this is student second method")
    
    class student(student,school):
    def_show3(self)
    Student2.show2(self)
    print("this is student third method")
    
    s=student3()
    s.school1()
    s.school2()
    s.school3()
    
