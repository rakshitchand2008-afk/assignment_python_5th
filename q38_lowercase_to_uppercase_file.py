source = input("Enter source text file name: ")
destination = input("Enter destination text file name: ")

try:
    with open(source, "r") as source_file:
        data = source_file.read()
    with open(destination, "w") as destination_file:
        destination_file.write(data.upper())
    print("Converted text written successfully.")
except FileNotFoundError:
    print("Source file does not exist.")
