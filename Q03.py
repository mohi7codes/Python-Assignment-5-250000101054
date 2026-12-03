name = input("Enter the file name: ")
f = open(name, "r", encoding="utf-8")
print(f.read(10))
f.close()