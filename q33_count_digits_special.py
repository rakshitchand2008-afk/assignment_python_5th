filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        data = file.read()
        digits = sum(1 for character in data if character.isdigit())
        special = sum(1 for character in data if not character.isalnum() and not character.isspace())
        print("Digits:", digits)
        print("Special characters:", special)
except FileNotFoundError:
    print("File does not exist.")
