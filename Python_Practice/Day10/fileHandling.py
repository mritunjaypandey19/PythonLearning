# Ex: Writing data in text file

file = open("D:/PythonLearning/Day10/test.txt", 'w')
file.write("This is my first line....\n")
file.write("This is my second line....\n")
file.write("This is my third line....\n")
file.write("This is my fourth line....\n")
file.write("This is my fifth line....\n")
file.close
print("Completed")

# Ex: Reading data text file
print("Reading the file data....")
file = open("D:/PythonLearning/Day10/test.txt", 'r')
file.close()

# Ex Appending data into text file

print("Appending more lines in the file data....")
file = open("D:/PythonLearning/Day10/test.txt", 'a')
file.write("This is my sixth line....\n")
file.write("This is my seventh line....")
file.close()
file1 = open("D:/PythonLearning/Day10/test.txt", 'r')
print(file1.read())
file1.close()
