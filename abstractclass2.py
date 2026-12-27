from abc import ABC, abstractmethod
class Employee:
    @abstractmethod
    def calculate_salary(self):
        pass
class Manager(Employee):
    def __init__(self,working_hour,rate_per_hour):
        self.working_hour=working_hour
        self.rate_per_hour=rate_per_hour
    def calculate_salary(self):
        salary=self.working_hour*self.rate_per_hour
        return salary
manager=Manager(160,500)
print("Manager salary:",manager.calculate_salary())