filename = input("Enter text file name: ")
count = int(input("How many lines do you want to enter? "))
lines = []

for number in range(1, count + 1):
    lines.append(input("Enter line " + str(number) + ": ") + "\n")

with open(filename, "w") as file:
    file.writelines(lines)
print("Lines written successfully.")
