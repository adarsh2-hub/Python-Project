class Animal:
    def make_sound(self):
        print("Animals different Sounds..")
class Dog:
    def make_sound(self):
        print("Bark")
class Cat:
    def make_sound(self):
        print("Meow")
animals=[Animal(),Dog(),Cat()]
for animal in animals:
    animal.make_sound()