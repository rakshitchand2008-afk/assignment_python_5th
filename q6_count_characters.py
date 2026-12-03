filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        data = file.read()
        print("Total characters:", len(data))
except FileNotFoundError:
    print("File does not exist.")
