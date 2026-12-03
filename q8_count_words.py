filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        words = file.read().split()
        print("Total words:", len(words))
except FileNotFoundError:
    print("File does not exist.")
