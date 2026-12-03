import os
name = input("Enter a new directory name: ")
if not os.path.exists(name):
    os.mkdir(name)
    print("Directory created.")
else:
    print("A path with that name already exists.")