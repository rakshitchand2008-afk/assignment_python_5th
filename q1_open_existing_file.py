filename = input("Enter text file name: ")

try:
    file = open(filename, "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File does not exist.")
