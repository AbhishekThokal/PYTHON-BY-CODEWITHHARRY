# Write a program to find out whether a given post is talking about " Abhi" or not.

post = input("Enter the post: ")

if("abhi" in post.lower()):
    print("This post is talking about abhi")

else:
    print("This post is not talking about abhi")