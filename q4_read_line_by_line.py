filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        line = file.readline()
        while line:
            print(line, end="")
            line = file.readline()
except FileNotFoundError:
    print("File does not exist.")
