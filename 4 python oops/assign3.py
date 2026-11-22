import math

class Shape:
    def area(self):
        print("Area method overridden")


# Circle Class
class Circle(Shape):

    def __init__(self, radius):   # __init__ not __inti__
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


# Rectangle Class
class Rectangle(Shape):   # class not def

    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b


# Square Class
class Square(Shape):   # class not def

    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s * self.s


# Example Usage
c = Circle(5)
r = Rectangle(4, 6)
s = Square(7)

print("Circle Area:", c.area())
print("Rectangle Area:", r.area())
print("Square Area:", s.area())