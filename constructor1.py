class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")
person1=Person("Adarsh",21)
person2=Person("Abhishek",23)
person1.introduce()
person2.introduce()