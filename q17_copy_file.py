source = input("Enter source file name: ")
destination = input("Enter destination file name: ")

try:
    with open(source, "r") as source_file:
        data = source_file.read()
    with open(destination, "w") as destination_file:
        destination_file.write(data)
    print("File copied successfully.")
except FileNotFoundError:
    print("Source file does not exist.")
