# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Create a Student class with a private variable __marks)
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Thursday, December 17, 2026 at 9:57 AM

# Write your Python solution below
class Student:
    def __init__(self , marks=0):
        self.__marks = 0
        self.set_marks(marks)

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")
    
    def get_marks(self):
        return self.__marks


s= Student()
s.set_marks(85)
print(s.get_marks())

s.set_marks(150)
print(s.get_marks())