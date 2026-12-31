class Big_Store:
    def __init__(self,grocery,fruits):
        self.grocery=grocery
        self.fruits=fruits
    def things(self):
        pass
class Small_Store(Big_Store):
    def things(self):
        print(f"Take the things successfully from Big Store these are:{self.grocery} and {self.fruits}")
ss=Small_Store("Rice","Banana")
ss.things()