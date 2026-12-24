# Write a python function to remove a givern word from a list ad strip it at the same time:

def rem(l, word):
    n = [] 
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n


l = ["Abhi", "Rohan", "Shubham", "an"]

print(rem(l, "an"))