class Shape:
    def calculate_area(self):
        pass
class Circle:
    def calculate_area(self):
        print("Calculate the Area of Circle..")
class Rectangle:
    def calculate_area(self):
        print("Calculate the Area of Rectangle..")
shapes=[Circle(),Rectangle()]
for shape in shapes:
    shape.calculate_area()