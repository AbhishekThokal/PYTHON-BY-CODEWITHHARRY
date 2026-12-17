# Basic String Slicing in Python
name = "PYTHON"

print(name[0:3])
print(name[2:5])
print(name[1:4])


#Negative slicing is used to access elements from the end of a list, string, or any other sequence. In Python, negative indices count from the end of the sequence, with -1 being the last element, -2 being the second last, and so on.
name = "PYTHON"

print(name[-4:-1])
print(name[-3:-1])

#positive slicing
print(name[0:3])
print(name[2:5])
print(name[1:4])

# Access String Characters (Indexing)
name = "Python"
print(name[0])
print(name[2])
print(name[4])


# reverse slicing
name = "PYTHON" 
print(name[::-1])