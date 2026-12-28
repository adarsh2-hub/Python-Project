class Bird:
    def fly(self):
        print("The bird is flying..")
class LittleBird(Bird):
    def fly(self):
        super().fly()
        print("The  little bird is not currectly flying..")
littlebird=LittleBird()
littlebird.fly()