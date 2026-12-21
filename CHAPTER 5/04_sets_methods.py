# Methods:
# add() method:
numbers = {10, 20, 30}
numbers.add(40)
print(numbers)

# remove method:
numbers = {10, 20, 30, 40}
numbers.remove(20)
print(numbers)

# discard method:
numbers = {10, 20, 30, 50}
numbers.discard(50)
print(numbers)

#Union method:
a = {10, 20, 30}
b = {30, 40, 50}
print(a.union(b))

# intersection method:
a = {10, 20, 30}
b = {20, 30, 40}
print(a.intersection(b))

# pop method:
numbers = {10, 20, 30, 40}
numbers.pop()
print(numbers)

# clear method:
numbers = {10, 20, 30, 40}
numbers.clear()
print(numbers)