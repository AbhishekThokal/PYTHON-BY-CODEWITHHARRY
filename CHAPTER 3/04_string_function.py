# String Functions in Python
name = "Python"
print(len(name)) #finding the length of the string using len() function

#Convert string to uppercase
name = "python"
print(name.upper()) #converting the string to uppercase using upper() method

#Convert string to lowercase
name = "PYTHON"
print(name.lower()) #converting the string to lowercase using lower() method

# Capitalize the first letter of the string
name = "abhishek thokal"
print(name.capitalize()) #converting the first letter of the string to uppercase using capitalize() method

# Title function
name = "abhishek thokal"
print(name.title()) #converting the first letter of each word to uppercase using title() method

# Strip function
name = "   abhishek thokal   "
print(name.strip()) #removing leading and trailing whitespaces using strip() method

# Replace function
name = "abhishek thokal"
print(name.replace("abhishek", "john")) #replacing a substring with another substring

# Find function
name = "abhishek thokal"
print(name.find("thokal")) #finding the index of a substring using find() method

# Count function
name = "abhishek thokal"
print(name.count("a")) #counting the occurrences of a substring using count() method

# startswith function
name = "abhishek thokal"
print(name.startswith("abhishek")) #checking if the string starts with a specific substring using

# endswith function
name = "abhishek thokal"
print(name.endswith("thokal")) #checking if the string ends with a specific substring using ends

# Split function
name = "abhishek thokal"
print(name.split()) #splitting the string into a list of substrings using split() method

# Join function
name = ["abhishek", "thokal"]
print(" ".join(name)) #joining a list of strings into a single string using join()
