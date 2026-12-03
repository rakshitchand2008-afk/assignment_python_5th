filename = input("Enter text file name: ")
position = int(input("Enter position to seek: "))

try:
    with open(filename, "r") as file:
        file.seek(position)
        print("File pointer changed to:", file.tell())
        print(file.read())
except FileNotFoundError:
    print("File does not exist.")
