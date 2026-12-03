name = input("Enter the existing file name: ")
f = open(name, "r", encoding="utf-8")
print(f.read())
f.close()