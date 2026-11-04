import math
class Shape:
    def __init__(self,color,is_filled) :
        self.color=color
        self.is_filled=is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")

class Circle(Shape):
    def __init__(self,color,is_filled,radius):
        self.radius=radius
        super().__init__(color,is_filled)

    def describe(self):
        print(f"It is a circle with area of  {math.pi*self.radius*self.radius:.2f} square centimeters") 
        super().describe()

class Square(Shape):
    def __init__(self,color,is_filled,width):
        self.width=width
        super().__init__ (color,is_filled)
    def describe(self):
        print(f"It is a square with an area of {self.width*self.width:.2f} square centimeters")
        super().describe()

class Triangle(Shape):
    def __init__(self,color,is_filled,base,height):
        self.base=base
        self.height=height
        super().__init__(color,is_filled)
    def describe(self):
        print(f"It is a triangle with an area of {0.5 * self.base * self.height:.2f} square centimeters")
        super().describe()

circle=Circle(color="red",is_filled=True,radius=5)
square=Square(color="blue", is_filled=False , width=8)
triangle=Triangle(color="green",is_filled=True, base=6, height=7)

circle.describe()
square.describe()
triangle.describe()