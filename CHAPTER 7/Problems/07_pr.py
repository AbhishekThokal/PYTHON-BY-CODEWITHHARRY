''' Write a program to print the following star pattern.
    *
   ***
  *****     for n = 3'''

n = int(input("Enter the number: "))
for i in range(1, n+1):
     print(" "* (n-i), end="") # is use to new line.
     print("*"* (2*i-1), end="")
     print("")

