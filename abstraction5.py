class Student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def display_info(self):
        print(f"Student Name is {self.name} and His Age is:{self.age}")
    def display_marks(self):
        print(f"Student Marks:{self.marks}")
student=Student("Goudru",21,90)
student.display_info()
student.display_marks()