import math

class Point:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    def getx(self):
        return self.__x
    
    def gety(self):
        return self.__y

    def distance_from_xy(self, x, y):
        return math.sqrt((x - self.__x)**2 + (y - self.__y)**2)
    
    def distance_from_point(self, point):
        return self.distance_from_xy(point.getx(), point.gety())
    
class Triangle:
    def __init__(self, vertice1, vertice2, vertice3):
        self.__points = [vertice1, vertice2, vertice3]
        self.__sides = [self.__points[i].distance_from_point(self.__points[(i+1) % 3]) for i in range(3)]

    def perimeter(self):
        return sum(self.__sides)
    
    def is_valid(self):
        a, b, c = self.__sides
        return a + b > c and a + c > b and b + c > a
    
    def area(self):
        p1, p2, p3 = self.__points

        x1, y1 = p1.getx(), p1.gety()
        x2, y2 = p2.getx(), p2.gety()
        x3, y3 = p3.getx(), p3.gety()

        return abs(
            x1*(y2 - y3) +
            x2*(y3 - y1) +
            x3*(y1 - y2)
        ) / 2

    
T = Triangle(Point(0, 0), Point(1, 0), Point(0, 1))

print(T.perimeter())