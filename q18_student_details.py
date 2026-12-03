filename = input("Enter text file name: ")
name = input("Enter student name: ")
roll_number = input("Enter roll number: ")
marks = input("Enter marks: ")

with open(filename, "w") as file:
    file.write("Name: " + name + "\n")
    file.write("Roll Number: " + roll_number + "\n")
    file.write("Marks: " + marks + "\n")
print("Student details written successfully.")
