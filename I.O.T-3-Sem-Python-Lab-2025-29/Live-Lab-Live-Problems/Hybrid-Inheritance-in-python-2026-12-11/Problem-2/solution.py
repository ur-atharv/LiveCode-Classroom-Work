# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 9:47 AM

# Write your Python solution below
class Shape:
    def __init__(self,name):
        self.name=name

    def describe(self):
        return f"This is a {self.name}"
    
class Rectangle(Shape):
    def __init__(self,name,width, height):
        self.name=name
        self.width=width
        self.height=height
    
    def area(self):
        return self.width*self.height

class Color:
    def __init__(self,Color):
        self.Color=color

    def get_Color(self):
        return self.color

class ColoredRectangle(Rectangle, Color):
    def __init__(self,name,width,height,color):
        self.name =name
        self.width=width
        self.height=height
        self.color=color

box= ColoredRectangle("rectangle",5,4,"green")
print(box.describe() +", area is"+ str(box.area())+",color is"+ box.get_Color())
