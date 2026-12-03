filename = input("Enter text file name: ")

try:
    file = open(filename, "r")
    print("Before close:", file.closed)
    file.close()
    print("After close:", file.closed)
except FileNotFoundError:
    print("File does not exist.")
