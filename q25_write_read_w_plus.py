filename = input("Enter text file name: ")
text = input("Enter text: ")

file = open(filename, "w+")
file.write(text)
file.seek(0)
print(file.read())
file.close()
