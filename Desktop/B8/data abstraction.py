#data abstraction
from abc import ABC abstract method
class vehicle(ABC):
    def __init__ (self):
        self.model_name="creta"
        self.year=2000
        
   def details(self):
       
class car(vahicle):
    def __init__ (self):
        super().__init__()
        
    def details(self):
        print("model name:", self.model_name ) 
        print("year is:",self.year)

c=car()
c.details()