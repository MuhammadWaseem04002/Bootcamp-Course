# Parent class Shape with area() and name()
# Children: Rectangle, Circle, Triangle
# Each overrides area()
# Loop over a list of mixed shapes and print each name and area
# Bonus: sort the shapes by area


from operator import methodcaller
class Shape:
    def area(self):
        return 0
    
    def name(self):
        return type(self).__name__
    

    

class Rectangle(Shape):
    def __init__ (self,len,wid):
        self.len=float(len)
        self.wid=float(wid)
    def area(self):
        return self.len*self.wid
        

class Circle(Shape):
    def __init__ (self,r):
        self.r=r
    def area(self):
        return 3.14*self.r**2
        
    

class Triangle(Shape):
    def __init__ (self,base,height):
        self.base=base
        self.height=height
    def area(self):
        return 0.5*self.base*self.height
   
   


shapes=[Rectangle(5,4),Circle(15),Triangle(4,8)]
for sh in sorted(shapes,key=methodcaller("area"),reverse=True):
    print(f"{sh.name()}: {sh.area()}")


# sorting




# c=Circle(15)
# print(f"{c.name()}: {c.area()}")

# t=Triangle(4,8)
# print(f'{t.name()}: {t.area()}')
