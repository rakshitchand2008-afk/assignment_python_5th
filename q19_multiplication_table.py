filename = input("Enter output file name: ")
number = int(input("Enter a number: ") )
limit = int(input("Enter table limit: "))

with open(filename, "w") as file:
    for multiplier in range(1, limit + 1):
        file.write(str(number) + " x " + str(multiplier) + " = " + str(number * multiplier) + "\n")
print("Multiplication table stored successfully.")
