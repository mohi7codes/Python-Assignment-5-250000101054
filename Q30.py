name = input("Enter an existing file name: ")
f = open(name, "r", encoding="utf-8")
f.close()
print("Is file closed?", f.closed)