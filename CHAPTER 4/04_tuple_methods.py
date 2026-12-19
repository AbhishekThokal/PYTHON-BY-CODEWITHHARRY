# Methods in tuple

# Count method:
numbers = (10, 20, 10, 30, 10, 40)
print(numbers.count(10)) #using count() method to count the occurrences of a specific element in the tuple

# Index method:
fruits = ("Apple", "Mango", "Banana", "Orange")
print(fruits.index("Banana")) #using index() method to find the index of a specific element in the tuple

# Length method:
numbers = (10, 20, 30, 40, 50)
print(len(numbers)) # using len() method find the lenght

# Sum method:
numbers = (10, 20, 30, 40)
print(sum(numbers)) 

# Sorted method:
numbers = (50, 10, 40, 20, 30)
print(sorted(numbers))

# reversed method:
numbers = (10, 20, 30, 40)
print(tuple(reversed(numbers)))

# Tuple slicing with step:
numbers = (10, 20, 30, 40, 50, 60)
print(numbers[::2])

# membership operator:
fruits = ("Apple", "Mango", "Banana")
print("Mango" in fruits)
print("Orange" in fruits)

# repetition (*) 
numbers = (10, 20)
print(numbers * 3)