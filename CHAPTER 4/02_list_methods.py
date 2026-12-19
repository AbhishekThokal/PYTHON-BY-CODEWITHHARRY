# List Methods
# append method:
friends = ["Abhi", "Coolie", "Charlie", "David"]
friends.append("suyash") # using append method to add an element to the list
print(friends)

# extend method:
friends.extend(["Eve", "Frank"])# using extend method to add multiple elements to the list
print(friends)

# insert method:
numbers = [10, 20, 30]
numbers.insert(2, 15) #using insert method to add an element at a specific index
print(numbers)

# Sort method:
numbers = [50, 10, 40, 20, 30]
numbers.sort() #using sort method to sort the list in ascending order
print(numbers)

# Reverse method:
numbers = [10, 20, 30, 40]
numbers.reverse() #using reverse method to reverse the list
print(numbers)

# Remove method:
numbers = [10, 20, 30, 40]
numbers.remove(20) #using remove method to remove a specific element from the list
print(numbers)

# Maximum and Minimum Method:
numbers = [10, 50, 30, 20, 40]
print("Maximum:", max(numbers)) #using max method to find the maximum element
print("Minimum:", min(numbers)) #using min method to find the minimum element

# pop method:
numbers = [10, 20, 30, 40, 50]
numbers.pop(2) #using pop method to remove an element at a specific index
print(numbers)