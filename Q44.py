import os
name = input("Enter the file name to delete: ")
if os.path.isfile(name):
    os.remove(name)
    print("File deleted.")
else:
    print("File not found.")