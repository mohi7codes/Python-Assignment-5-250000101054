import os
old = input("Enter the current text file name: ")
new = input("Enter the new text file name: ")
if os.path.isfile(old):
    os.rename(old, new)
    with open(new, "r", encoding="utf-8") as f:
        print(f.read())
else:
    print("File not found.")