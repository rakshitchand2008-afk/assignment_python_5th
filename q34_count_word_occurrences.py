filename = input("Enter text file name: ")
word = input("Enter word to count: ").lower()

try:
    with open(filename, "r") as file:
        words = file.read().lower().split()
        count = sum(1 for item in words if item.strip(".,!?;:\\(\\)[]{}\"'") == word)
        print("Occurrences:", count)
except FileNotFoundError:
    print("File does not exist.")
