filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()
        for line in reversed(lines):
            print(line, end="")
except FileNotFoundError:
    print("File does not exist.")
