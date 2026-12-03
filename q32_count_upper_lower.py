filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        data = file.read()
        uppercase = sum(1 for character in data if character.isupper())
        lowercase = sum(1 for character in data if character.islower())
        print("Uppercase letters:", uppercase)
        print("Lowercase letters:", lowercase)
except FileNotFoundError:
    print("File does not exist.")
