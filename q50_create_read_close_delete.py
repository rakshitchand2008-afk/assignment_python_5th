import os

filename = input("Enter temporary file name: ")
text = input("Enter text to write: ")

file = open(filename, "w")
file.write(text)
file.close()
print("File closed:", file.closed)

file = open(filename, "r")
print("Contents:", file.read())
file.close()

if os.path.exists(filename):
    os.remove(filename)
    print("File deleted successfully.")
