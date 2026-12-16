#Types of Operators in python
#1. Arithmetic Operators
#2. Comparison Operators
#3. Logical Operators
#4. Assignment Operators


#Arithmetic Operators: +, -, *, /, %, **, //
a = 10  # 10 and 3 is a operand
b = 3

print("Addition (+):", a + b) # (+,-,*,/,%,**,//) are operators
print("Subtraction (-):", a - b)
print("Multiplication (*):", a * b)
print("Division (/):", a / b)
print("Modulus (%):", a % b)
print("Floor Division (//):", a // b)
print("Exponent (**):", a ** b)


# Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=
a = 10
print("Assign (=):", a)

a += 5
print("Add and Assign (+=):", a)

a -= 3
print("Subtract and Assign (-=):", a)

a *= 2
print("Multiply and Assign (*=):", a)

a /= 4
print("Divide and Assign (/=):", a)

a %= 3
print("Modulus and Assign (%=):", a)


#Comparison Operators: ==, !=, >, <, >=, <=
a = 10
b = 5

print("Equal to (==):", a == b)
print("Not Equal to (!=):", a != b)
print("Greater than (>):", a > b)
print("Less than (<):", a < b)
print("Greater than or Equal (>=):", a >= b)
print("Less than or Equal (<=):", a <= b)


# logical Operators: and, or, not
a = 10
b = 5

print("AND Operator:", a > 5 and b < 10)
print("OR Operator:", a > 15 or b < 10)
print("NOT Operator:", not(a > 5))