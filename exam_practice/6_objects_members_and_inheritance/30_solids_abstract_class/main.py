from abc import ABC, abstractmethod
from math import pi

class Solid(ABC):

    def __init__(self):

        self.__shape = "Solid"

    @abstractmethod
    def volume(self):
        pass

    @property
    def shape(self):
        return self.__shape
    
    @shape.setter
    def shape(self, name):
        self.__shape += " " + name

class Sphere(Solid):

    def __init__(self, name, r):
        super().__init__()
        self.shape = name
        self.r = r

    def volume(self):
        return (4/3) * (pi) * (self.r*self.r*self.r)
    
class Cuboid(Solid):

    def __init__(self, name, a, b, c):
        super().__init__()
        self.shape = name
        self.a = a
        self.b = b
        self.c = c

    def volume(self):
        return self.a * self.b * self.c
    
class Cylinder(Solid):

    def __init__(self, name, r, h):
        super().__init__()
        self.shape = name
        self.r = r
        self.h = h

    def volume(self):
        return pi * (self.r*self.r) * self.h
    
class Cube(Cuboid):

    def __init__(self, a):
        super().__init__("Cuboid", a, a, a)

class EquilateralCylinder(Cylinder):

    def __init__(self, r):
        super().__init__("Cylinder", r, 2*r)

def main():

    solid1 = Sphere("Sphere", 2)
    solid2 = Cuboid("Cuboid", 2, 3, 4)
    solid3 = Cylinder("Cylinder", 1, 5)
    solid4 = Cube(3)
    solid4.shape = "Cube"
    solid5 = EquilateralCylinder(2)
    solid5.shape = "Equilateral cylinder"

    results = [solid1, solid2, solid3, solid4, solid5]

    for result in results:
        print(result.shape)
        print(result.volume())


if __name__ == "__main__":
    main()
