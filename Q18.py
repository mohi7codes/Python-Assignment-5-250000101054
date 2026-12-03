name = input("Enter student name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
file = input("Enter a file name: ")
with open(file, "w", encoding="utf-8") as f:
    f.write(f"Name: {name}\nRoll number: {roll}\nMarks: {marks}\n")
print("Student details saved.")