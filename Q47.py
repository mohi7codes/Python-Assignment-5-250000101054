import os
name = input("Enter a path: ")
if os.path.isfile(name):
    print("The path is a file.")
elif os.path.isdir(name):
    print("The path is a directory.")
else:
    print("The path does not exist.")