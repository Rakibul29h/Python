class Employee:
    def __init__(self,name,salary): # Dunder method 
        self.name = name
        self.salary=salary

    def get_details(self):
        print(f"Hello, {self.name}. Your salary is {self.salary}")

class Programmer(Employee):
    def __init__(self, name, salary,language):
        super().__init__(name, salary)
        self.language=language
    
rakibul = Employee("Rakibul", 20000)

rakibul.get_details();
    