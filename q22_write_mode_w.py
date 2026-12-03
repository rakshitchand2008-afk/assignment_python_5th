filename = input("Enter text file name: ")
text = input("Enter text: ")

file = open(filename, "w")
file.write(text)
file.close()
print("File opened in write mode and text written.")
