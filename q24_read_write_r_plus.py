filename = input("Enter text file name: ")
text = input("Enter text to write at the beginning: ")

try:
    file = open(filename, "r+")
    file.write(text)
    file.seek(0)
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File does not exist.")
