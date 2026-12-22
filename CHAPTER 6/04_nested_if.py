# Nested if statement:
age = int(input("enter your age: "))
citizen = True

if age >= 18:
    if citizen == True:
        print("You can vote")
    else:
        print("You must be a citizen")
else:
    print("You are underage")