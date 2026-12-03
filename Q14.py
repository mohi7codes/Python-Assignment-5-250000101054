name = input("Enter a file name: ")
text = input("Enter text to save: ")
with open(name, "w", encoding="utf-8") as f:
    f.write(text + "\n")
print("Text saved to", name)