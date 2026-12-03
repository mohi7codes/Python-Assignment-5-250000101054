num = int(input("Enter a number: "))
name = input("Enter a file name: ")
with open(name, "w", encoding="utf-8") as f:
    for i in range(1, 11):
        f.write(f"{num} x {i} = {num * i}\n")
print("Multiplication table saved to", name)