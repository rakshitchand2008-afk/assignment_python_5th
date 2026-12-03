filename = input("Enter text file name: ")

try:
    with open(filename, "r") as file:
        words = file.read().split()
        cleaned_words = [word.strip(".,!?;:\\(\\)[]{}\"'") for word in words]
        if cleaned_words:
            print("Longest word:", max(cleaned_words, key=len))
        else:
            print("The file has no words.")
except FileNotFoundError:
    print("File does not exist.")
