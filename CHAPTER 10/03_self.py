class Employee: 
    language = "Python" # This is a class attribute
    salary = 8500000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")


abhi = Employee()
# abhi.language = "JavaScript" # This is an instance attribute
abhi.greet()
abhi.getInfo() 
# Employee.getInfo(abhi)
 