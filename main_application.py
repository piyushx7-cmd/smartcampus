from student_registration import evaluate_student
from course_enrollment import enroll_courses
from student_records import manage_student_records
from search_sort_students import search_and_sort
from fee_calculation import calculate_fee
from file_manager import file_handling
from directory_scanner import scan_directory
from performance_analytics import performance_analysis

while True:
    print("\n========== SMART CAMPUS MANAGEMENT SYSTEM ==========")
    print("1. Student Registration")
    print("2. Course Enrollment")
    print("3. Student Records")
    print("4. Sorting & Searching")
    print("5. Fee Calculation")
    print("6. File Handling")
    print("7. Directory Scanner")
    print("8. Performance Analytics")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        evaluate_student()

    elif choice == "2":
        enroll_courses()

    elif choice == "3":
        manage_student_records()

    elif choice == "4":
        search_and_sort()

    elif choice == "5":
        calculate_fee()

    elif choice == "6":
        file_handling()

    elif choice == "7":
        scan_directory()

    elif choice == "8":
        performance_analysis()

    elif choice == "9":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")