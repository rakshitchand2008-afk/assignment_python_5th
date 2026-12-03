first_file = input("Enter first file name: ")
second_file = input("Enter second file name: ")
merged_file = input("Enter merged output file name: ")

try:
    with open(first_file, "r") as file:
        first_data = file.read()
    with open(second_file, "r") as file:
        second_data = file.read()
    with open(merged_file, "w") as file:
        file.write(first_data)
        if first_data and not first_data.endswith("\n"):
            file.write("\n")
        file.write(second_data)
    print("Files merged successfully.")
except FileNotFoundError:
    print("One or more input files do not exist.")
