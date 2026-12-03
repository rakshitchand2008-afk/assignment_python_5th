filename = input("Enter text file name: ")
word = input("Enter word to search: ")

try:
    with open(filename, "r") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line, end="")
except FileNotFoundError:
    print("File does not exist.")
