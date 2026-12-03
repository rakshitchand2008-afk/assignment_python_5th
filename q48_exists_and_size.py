import os

path = input("Enter file path: ")

if os.path.exists(path):
    print("Path exists.")
    print("Size:", os.path.getsize(path), "bytes")
else:
    print("Path does not exist.")
