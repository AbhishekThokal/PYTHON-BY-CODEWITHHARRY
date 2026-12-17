name = "Abhishek" #String represented by double quotes ("",'','''''') # Assigning a string value to the variable 'name'
print(name)

#String Concatenation
name1 = "Abhishek"
name2 = "Thokal"
full_name = name1 + " " + name2 #using + operator to concatenate two strings with a space in between
print(full_name)

#Find string length
name = "Python"
print(len(name)) #finding the length of the string using len() function

#Convert string to uppercase
name = "python"
print(name.upper()) #converting the string to uppercase using upper() method

#Convert string to lowercase
name = "PYTHON"
print(name.lower()) #converting the string to lowercase using lower() method    

# Take String Input from User
name = input("Enter your name: ")
print("Welcome", name)