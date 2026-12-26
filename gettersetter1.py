class Student:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age#Private attribute
    # Getter for age
    def get_age(self):
        return self.__age
    def get_name(self):
        return self.__name
    def set_name(self,name):
        return self.__name
    # Setter for age
    def set_age(self,age):
        if age>0:# Validation
            self.__age=age
        else:
            print("Invalid Age")
#Usage
student=Student("Anita",20)
print("Age:",student.get_age())# Accessing age wiht getter
student.set_age(21)# Modifying the age with setter
print("Updated Age:",student.get_age())
student.set_name("Avinash")
print("Updated Name:",student.get_name())