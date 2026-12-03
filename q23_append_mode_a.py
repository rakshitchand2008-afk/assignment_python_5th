filename = input("Enter text file name: ")
text = input("Enter text to append: ")

file = open(filename, "a")
file.write(text)
file.close()
print("File opened in append mode and text added.")
