filename = input("Enter text file name: ")
word = input("Enter word to search: ").lower()

try:
    with open(filename, "r") as file:
        words = file.read().lower().split()
        cleaned_words = [item.strip(".,!?;:\\(\\)[]{}\"'") for item in words]
        if word in cleaned_words:
            print("The word exists in the file.")
        else:
            print("The word does not exist in the file.")
except FileNotFoundError:
    print("File does not exist.")
