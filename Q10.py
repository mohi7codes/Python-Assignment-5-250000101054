name = input("Enter the file name: ")
f = open(name, "r", encoding="utf-8")
lines = f.readlines()
f.close()
for line in reversed(lines):
    print(line, end="")