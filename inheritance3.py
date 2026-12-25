class Vehicle:
    def __init__(self):
        pass
    def start(self):
        print("Vehicle is Started")
class Bike(Vehicle):
    def ride(self):
        print("Bike is riding..")
vehicle_bike=Bike()
print(vehicle_bike.ride(),vehicle_bike.start())