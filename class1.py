class Mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def diplay_info(self):
        print(f"Mobile brand is {self.brand} and its price is {self.price}")
mobile1=Mobile("Redmi 11 Prime",14500)
mobile2=Mobile("Redmi Note 9",15000)
mobile1.diplay_info()
mobile2.diplay_info()