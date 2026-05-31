def file_handling():

    with open("student_records.txt", "w") as file:
        file.write("ID,Name,Marks\n")
        file.write("101,Arjun,85\n")
        file.write("102,Meera,92\n")

    print("Records written successfully!")

    with open("student_records.txt", "r") as file:
        data = file.read()

    print(data)
    