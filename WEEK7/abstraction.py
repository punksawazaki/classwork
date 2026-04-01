import math

class Shape:
    def __init__(self, c):
        self.color = c

    def get_color(self):
        return self.color
    
    def get_area(self) -> float:
        pass

class Square(Shape):
    def __init__(self, c, side):
        super().__init__(c)
        self.side = side

    def get_area(self):
        return self.side * self.side
    
class Circle(Shape):
    def __init__(self, c, r):
        super().__init__(c)
        self.radius = r

    def get_area(self):
        return math.pi * self.radius ** 2
    
A = Square("red", 10.5)
print(A.get_color())
print(A.get_area())

B = Circle("blue", 20)
print(B.get_color())
print(B.get_area())