class Employee:
    def __init__(self,name,designation,salary=30000):
        self.name=name
        self.designation=designation
        self.salary=salary
    def display_details(self):
        print(f"Employee Name is {self.name}\n Their Designation {self.designation} and Their Salary is {self.salary}")
employee1=Employee("Adarsh","Software-Engineer",100000)
employee2=Employee("Abhishek","Mechanical-Engineer",150000)
employee3=Employee("Hammu","Farmer")
employee1.display_details()
employee2.display_details()
employee3.display_details()