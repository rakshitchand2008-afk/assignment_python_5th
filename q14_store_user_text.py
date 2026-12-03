filename = input("Enter text file name: ")
text = input("Enter text to store: ")

with open(filename, "w") as file:
    file.write(text)
print("Text stored successfully.")
