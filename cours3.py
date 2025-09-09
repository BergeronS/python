from abc import ABC, abstractmethod
from typing import override

class Shape(ABC):
    def __init__(self):
        self.color = [0, 0, 0]
        self.center = [0, 0]
        
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetre(self):
        pass
        
    @override
    def move(self, dx, dy):
        self.center[0] += dx
        self.center[1] += dy

class Rectangle(Shape):
    # name mangling pas necessaire a linterieur de la classe juste a lexterieur
    def __init__(self, width, height):
        super().__init__()
        self._width = width # protected
        self.__height = height # private

    @property # accesseur, en lecture
    def width(self):
        return self._width
    
    @width.setter # mutateur, en ecriture
    def width(self, value):
        self._width = value

    @property # accesseur, en lecture
    def height(self):
        return self.__height
    
    @height.setter # mutateur, en ecriture
    def height(self, value):
        self.__height = value
    
    def draw(self):
        pass

    def area(self):
        return self._width * self.__height

    def perimetre(self):
        return 2 * (self._width + self.__height)

    def set_width(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError('')
        if value <= 0:
            raise ValueError('')

    def move(self, dx, dy):
        super().move(dx, dy)
        print('yes')

# s = Shape()
r = Rectangle(10,10)

print(r.width)
r.height = -10
print(r.height)

price_by_surface = 2
print(f'Prix: {r.area() * price_by_surface}')

