filename = input("Enter text file name: ")
position = int(input("Enter starting position: "))

try:
    with open(filename, "r") as file:
        file.seek(position)
        print(file.read())
except FileNotFoundError:
    print("File does not exist.")
