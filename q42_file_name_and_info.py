import os

path = input("Enter file name or path: ")

if os.path.isfile(path):
    print("Name:", os.path.basename(path))
    print("Absolute path:", os.path.abspath(path))
    print("Size:", os.path.getsize(path), "bytes")
    print("Extension:", os.path.splitext(path)[1])
else:
    print("It is not a file.")
