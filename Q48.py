import os
name = input("Enter a file path: ")
if os.path.exists(name):
    print("Path exists.")
    print("Size in bytes:", os.path.getsize(name))
else:
    print("Path does not exist.")