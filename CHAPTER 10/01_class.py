class Employee: 
    language = "Py" # This is a class attribute
    salary = 1400000


abhi = Employee()
abhi.name = "Abhi" # This is an instance attribute
print(abhi.name, abhi.language, abhi.salary)

abhishek = Employee()
abhishek.name = "Abhishek Thokal"
print(abhishek.name, abhishek.salary, abhishek.language)

# Here name is instance attribute and salary and language are class attributes as they directly belong to the class