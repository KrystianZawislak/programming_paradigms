from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    
    def __init__(self):
        self.__shape = "Shape"
    
    @property
    def shape(self):
        return self.__shape
        
    @shape.setter
    def shape(self, new_shape):
        self.__shape = self.__shape + " " + new_shape
        
    @abstractmethod
    def area(self):
        pass
    
class Circle(Shape):
    
    def __init__(self, radius):
        super().__init__()
        self.shape = "Circle"
        self.radius = radius
    
    def area(self):
        return (self.radius**2)*pi
        
class Triangle(Shape):
    
    def __init__(self, a, b, c):
        super().__init__()
        self.shape = "Triangle"
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        half_the_perimeter = (self.a+self.b+self.c) / 2.0
        return (half_the_perimeter * (half_the_perimeter - self.a) * (half_the_perimeter - self.b) * (half_the_perimeter - self.c))**(1/2)
        
class Rectangle(Shape):
    
    def __init__(self, a, b):
        super().__init__()
        self.shape = "Rectangle"
        self.a = a
        self.b = b
    
    def area(self):
        return self.a * self.b
        
class EquilateralTriangle(Triangle):
    
    def __init__(self, a):
        super().__init__(a, a, a)
        self.number_of_sides = 3

class Square(Rectangle):
    
    def __init__(self, a):
        super().__init__(a, a)
        self.number_of_sides = 4

class Plato:
    def vertices(self):
        return round(2 - len(self.faces()) + len(self.faces()) * (self.faces()[0].number_of_sides / 2))

class Solid(Shape):

    def __init__(self, face_list):
        super().__init__()
        self.shape = "Solid"
        self.face_list = face_list
        

    def area(self):
        total_area = 0
        for face in self.face_list:
            total_area += face.area()
        return total_area
    
    @abstractmethod
    def faces(self):
        pass

class Octahedron(Solid, Plato):

    def __init__(self, a):
        self.a = a
        super().__init__(self.faces())
        self.shape = "Octahedron"
        
    def faces(self):
        return [EquilateralTriangle(self.a) for _ in range(8)]
    
class Icosahedron(Solid, Plato):

    def __init__(self, a):
        self.a = a
        super().__init__(self.faces())
        self.shape = "Icosahedron"

    def faces(self):
        return [EquilateralTriangle(self.a) for _ in range(20)]
    
class RegularTriangularPrism(Solid):

    def __init__(self, a):
        self.a = a
        super().__init__(self.faces())
        self.shape = "Regular triangular prism"

    def faces(self):
        return [Square(self.a) for _ in range(3)] + [EquilateralTriangle(self.a) for _ in range(2)]
    
    def vertices(self):
        return 6

def main():
    figures = []
    figures.append(Octahedron(2))
    figures.append(Icosahedron(1))
    figures.append(RegularTriangularPrism(3))
    
    for figure in figures:
        print(figure.shape, figure.area(), figure.vertices())

if __name__ == "__main__":
    main()
