import os
old = input("Enter the current file name: ")
new = input("Enter the new file name: ")
if os.path.isfile(old):
    os.rename(old, new)
    print("File renamed to", new)
else:
    print("File not found.")