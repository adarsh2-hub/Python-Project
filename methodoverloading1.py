class MathOperation:
    def add(self,a,b,c=0):
        return a+b+c#Handles both 2 and 3 parameter cases
math=MathOperation()
print(math.add(5,10))#Two arguments
print(math.add(5,10,15))#Three arguments