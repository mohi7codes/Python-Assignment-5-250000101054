import os
name = input("Enter a directory path: ")
if os.path.isdir(name):
    for item in os.listdir(name):
        print(item)
else:
    print("Directory not found.")