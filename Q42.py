import os
name = input("Enter a file path: ")
if os.path.exists(name):
    info = os.stat(name)
    print("File name:", os.path.basename(name))
    print("Size in bytes:", info.st_size)
    print("Last modified time:", info.st_mtime)
else:
    print("Path does not exist.")