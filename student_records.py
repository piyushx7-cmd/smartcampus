def manage_student_records():

    students = [
        {"name": "Priya", "age": 20, "grades": [85, 90, 78]},
        {"name": "Rahul", "age": 21, "grades": [72, 88, 91]},
        {"name": "Anita", "age": 19, "grades": [95, 89, 92]}
    ]

    print("\n--- Student Records ---")

    for student in students:
        print(student)

    event_a = {"Priya", "Rahul", "Anita"}
    event_b = {"Rahul", "Anita", "Sneha"}

    print("Common Participants:", event_a & event_b)
    print("All Participants:", event_a | event_b)
    