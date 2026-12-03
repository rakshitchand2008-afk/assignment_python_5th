filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        data = file.read().lower()
        print("Number of vowels:", sum(1 for character in data if character in "aeiou"))
except FileNotFoundError:
    print("File does not exist.")
