

#encapsulation
class parent:
    def __init__ (self):
        self._a=10
        self._b=15
        
    def details(self):
      print("value of a in parent is:",self._a)
      print("value of b in parent is:",self._b)
    
class child(parent):
    def __init__ (self):
      super().__init__()
    def show(self):
        print("value of b in child class:",self._b)

obj=child()
obj.details()
obj.show()
print(obj._b)
