import os
name = input("Enter a file path: ")
if os.path.isfile(name):
    print("The file exists.")
else:
    print("The file does not exist.")