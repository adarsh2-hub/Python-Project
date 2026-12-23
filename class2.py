class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_into(self):
        print(f"Student Name is:{self.name}\nStudent Marks is:{self.marks}")
stud1=Student("Naveen",89)
stud2=Student("Anil",90)
stud1.display_into()
stud2.display_into()