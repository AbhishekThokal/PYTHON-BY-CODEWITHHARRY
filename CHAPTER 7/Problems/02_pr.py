# Write a program to greet all the person names stored in a list 'l' and which starts with S.
# l = ["Abhi","soham","sachin","kunal"]

l = ["Abhi", "soham", "sachin", "kunal"]

for name in l:
    if name.startswith("s"):
        print("Hello", name)