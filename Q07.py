name = input("Enter the file name: ")
f = open(name, "r", encoding="utf-8")
print("Line count:", sum(1 for line in f))
f.close()