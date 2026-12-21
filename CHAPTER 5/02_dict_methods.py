# Methods of Dictionary:

# items() method:
student = {
    "name": "Abhishek",
    "age": 20,
    "marks": 95
}
print(student.items())

# keys() and  values method:
student = {
    "name": "Abhishek",
    "age": 20,
    "marks": 95
}
print(student.keys()) # keys() method used to print the keys.
print(student.values()) #values() method used to print the values

# Update method:
student = {
    "name": "Abhishek",
    "age": 20
}
student.update({"marks": 95})
student.update({"name":"Sidharth"})
print(student)

# Get method:
student = {
    "name": "Abhishek",
    "age": 20,
    "marks": 95
}
print(student.get("name"))
print(student.get("age"))

# Pop method:
student = {
    "name": "Abhishek",
    "age": 20,
    "marks": 95
}
student.pop("age")
print(student)

# Clear method:
student = {
    "name": "Abhishek",
    "age": 20,
    "marks": 95
}
student.clear()
print(student)

# copy method:
student = {
    "name": "Abhishek",
    "age": 20,
    "marks": 95
}
new_student = student.copy()
print(new_student)

# setdefault method:
student = {
    "name": "Abhishek",
    "age": 20
}
student.setdefault("city", "Pune")
print(student)

# fromkeys method:
keys = ("name", "age", "city")
student = dict.fromkeys(keys, "Unknown")
print(student)