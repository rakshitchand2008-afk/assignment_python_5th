filename = input("Enter text file name: ")
text = input("Enter text to write or append: ")

with open(filename, "w") as file:
    file.write(text)

with open(filename, "r") as file:
    print("After write mode:", file.read())

with open(filename, "a") as file:
    file.write(" | Appended text")

with open(filename, "r") as file:
    print("After append mode:", file.read())
