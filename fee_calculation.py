def calculate_fee():
    tuition = float(input("Enter tuition fee: "))
    hostel = float(input("Enter hostel fee: "))
    transport = float(input("Enter transport fee: "))

    total = tuition + hostel + transport

    print("Total Fee:", total)