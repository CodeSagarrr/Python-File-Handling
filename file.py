with open("test.txt" , "w") as file:
    file.write("Learning Python")

with open("test.txt" , "r") as file:
    print(file.read())