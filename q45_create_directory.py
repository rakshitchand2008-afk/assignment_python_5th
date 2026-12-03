import os

directory_name = input("Enter directory name to create: ")

if not os.path.exists(directory_name):
    os.mkdir(directory_name)
    print("Directory created successfully.")
else:
    print("Directory already exists.")
