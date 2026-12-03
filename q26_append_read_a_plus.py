filename = input("Enter text file name: ")
text = input("Enter text to append: ")

file = open(filename, "a+")
file.write(text)
file.seek(0)
print(file.read())
file.close()
