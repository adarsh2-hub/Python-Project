class Calculator:
    def multiply(self,a,b,c=0):
        return a*b*c
calc=Calculator()
print(calc.multiply(40,1))
print(calc.multiply(40,3,3))