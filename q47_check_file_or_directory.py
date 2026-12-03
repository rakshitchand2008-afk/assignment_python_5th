import os

path = input("Enter path: ")

if os.path.isfile(path):
    print("It is a file.")
elif os.path.isdir(path):
    print("It is a directory.")
else:
    print("It is neither a file nor a directory.")
