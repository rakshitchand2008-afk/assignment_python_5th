import os

path = input("Enter file or path name: ")

if os.path.exists(path):
    print("The path exists.")
else:
    print("The path does not exist.")
