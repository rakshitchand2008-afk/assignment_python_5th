filename = input("Enter text file name: ")

with open(filename, "w") as file:
    for number in range(1, 6):
        name = input("Enter student " + str(number) + " name: ")
        file.write(name + "\n")
print("Names written successfully.")
