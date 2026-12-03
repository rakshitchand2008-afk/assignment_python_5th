filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        print("Total lines:", len(file.readlines()))
except FileNotFoundError:
    print("File does not exist.")
