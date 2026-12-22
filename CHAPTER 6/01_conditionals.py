# types of conditional
# 1. if
# 2. if-else
# 3. if-elif-else
# 4. Nested if

# if statement:
age = 20
if age >= 18:
    print("You are eligible to vote")


# if-else statement:
age = int(input("enter the age : "))
if age >= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")


#if-elif-else statement:
marks = int(input("enter your marks: "))
if marks >= 90:
    print("grade A+")
elif marks >= 80:
    print("grade B+")
elif marks >= 70:
    print("grade C+")
else:
    print("fail")    


# Nested-if statement:
age = 20
citizen = True

if age >= 18:
    if citizen == True:
        print("You can vote")
    else:
        print("You must be a citizen")
else:
    print("You are underage")
