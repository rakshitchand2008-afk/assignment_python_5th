filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        print("Initial position:", file.tell())
        file.read(5)
        print("Position after reading 5 characters:", file.tell())
except FileNotFoundError:
    print("File does not exist.")
