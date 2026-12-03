filename = input("Enter new text file name: ")
message = input("Enter welcome message: ")

with open(filename, "w") as file:
    file.write(message)
print("Welcome message written successfully.")
