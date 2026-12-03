name = input("Enter an existing file name: ")
text = input("Enter text to append: ")
with open(name, "a", encoding="utf-8") as f:
    f.write(text + "\n")
print("Text appended to", name)