class Shape:
    def draw(self):
        print("Drawing shape..")
class Circle(Shape):
    def draw(self):
        print("Drawing the cirlce..")
shape=Shape()
shape.draw()
circle=Circle()
circle.draw()