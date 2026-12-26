class Animal:
    def sound(self):
        print("This animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")#Overrides the parent class method
animal=Animal()
animal.sound()
dog=Dog()
dog.sound()#Calls the overridden method in a Dog class