import math
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total


print(Rectangle(3, 4).area())      # 12
print(round(Circle(1).area(), 5))  # 3.14159
print(total_area([]))              # 0

shapes = [Rectangle(3, 4), Circle(1), Rectangle(2, 5)]
print(round(total_area(shapes), 5))  # 25.14159

# Shape()  # TypeError: an abstract class cannot be instantiated
