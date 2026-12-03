filename = input("Enter text file name: ")
character = input("Enter starting character: ")

try:
    with open(filename, "r") as file:
        for line in file:
            if line.startswith(character):
                print(line, end="")
except FileNotFoundError:
    print("File does not exist.")
