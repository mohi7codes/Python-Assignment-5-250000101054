import os
name = "assignment5_temp.txt"
f = open(name, "w", encoding="utf-8")
f.write(input("Enter text to save: "))
f.close()
f = open(name, "r", encoding="utf-8")
print("File contents:", f.read())
f.close()
os.remove(name)
print("File closed and deleted.")