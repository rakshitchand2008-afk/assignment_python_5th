filename = input("Enter output file name: ")

with open(filename, "w") as file:
    for number in range(1, 101):
        file.write(str(number) + "\n")
print("First 100 natural numbers stored successfully.")
