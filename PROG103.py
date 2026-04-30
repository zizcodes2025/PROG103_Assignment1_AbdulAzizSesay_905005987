# ==========================================
# CLINIC QUEUE MANAGEMENT SYSTEM
# Principle of Structured Programming Assignment
# ==========================================

# List to store patient records
patients = []git add

# =========================
# FUNCTION: Register Patient
# =========================
# =========================
# FUNCTION: Register Patient
# =========================
def register_patient():

    print("\n===================================")
    print("        REGISTER PATIENT")
    print("===================================")

    # Validate patient name
    while True:
        name = input("Enter patient name: ").strip()

        if name == "":
            print("Name cannot be empty.")

        elif not name.replace(" ", "").isalpha():
            print("Name must contain letters only.")

        else:
            break

    # Validate age
    while True:

        try:
            age = int(input("Enter age: "))

            if age <= 0:
                print("Age must be greater than 0.")

            else:
                break

        except ValueError:
            print("Invalid input. Enter numbers only.")

    # Validate gender
    while True:
        gender = input("Enter gender: ").strip().lower()

        if gender == "":
            print("Gender cannot be empty.")

        elif not gender.isalpha():
            print("Gender must contain letters only.")

        else:
            break

    # Validate symptoms
    while True:
        symptoms = input("Enter symptoms: ").strip()

        if symptoms == "":
            print("Symptoms cannot be empty.")

        elif symptoms.replace(" ", "").isdigit():
            print("Symptoms must be text.")

        else:
            break

    # Validate emergency input
    while True:
        emergency = input("Emergency case? (Yes/No): ").lower()

        if emergency == "yes" or emergency == "no":
            break

        else:
            print("Please enter Yes or No.")

    # Create patient dictionary
    patient = {
        "name": name.title(),
        "age": age,
        "gender": gender.title(),
        "symptoms": symptoms.title(),
        "emergency": emergency
    }

    # Emergency patients go first
    if emergency == "yes":
        patients.insert(0, patient)
        print("\nEmergency patient added to front of queue.")

    else:
        patients.append(patient)
        print("\nPatient added successfully.")

    print(f"Current Queue Size: {len(patients)}")

# =========================
# FUNCTION: Display Queue
# =========================
def display_queue():

    print("\n===================================")
    print("          CURRENT QUEUE")
    print("===================================")

    if len(patients) == 0:
        print("No patients in the queue.")

    else:

        for index, patient in enumerate(patients, start=1):

            print(f"\nQueue Number: {index}")
            print(f"Name       : {patient['name']}")
            print(f"Age        : {patient['age']}")
            print(f"Gender     : {patient['gender']}")
            print(f"Symptoms   : {patient['symptoms']}")
            print(f"Emergency  : {patient['emergency'].upper()}")

# =========================
# FUNCTION: Process Patient
# =========================
def process_patient():

    print("\n===================================")
    print("       PROCESS NEXT PATIENT")
    print("===================================")

    if len(patients) == 0:
        print("No patients available.")

    else:

        next_patient = patients.pop(0)

        print("\nNow Processing:")
        print(f"Name      : {next_patient['name']}")
        print(f"Symptoms  : {next_patient['symptoms']}")
        print(f"Emergency : {next_patient['emergency'].upper()}")

        print("\nPatient processed successfully.")

# =========================
# FUNCTION: Search Patient
# =========================
def search_patient():

    print("\n===================================")
    print("          SEARCH PATIENT")
    print("===================================")

    search_name = input("Enter patient name: ").lower()

    found = False

    for patient in patients:

        if patient["name"].lower() == search_name:

            print("\nPatient Found")
            print("-----------------------------------")
            print(f"Name       : {patient['name']}")
            print(f"Age        : {patient['age']}")
            print(f"Gender     : {patient['gender']}")
            print(f"Symptoms   : {patient['symptoms']}")
            print(f"Emergency  : {patient['emergency'].upper()}")

            found = True
            break

    if found == False:
        print("Patient not found.")

# =========================
# FUNCTION: Queue Summary
# =========================
def queue_summary():

    print("\n===================================")
    print("          QUEUE SUMMARY")
    print("===================================")

    total_patients = len(patients)
    emergency_cases = 0
    normal_cases = 0

    for patient in patients:

        if patient["emergency"] == "yes":
            emergency_cases += 1
        else:
            normal_cases += 1

    print(f"Total Patients   : {total_patients}")
    print(f"Emergency Cases  : {emergency_cases}")
    print(f"Normal Cases     : {normal_cases}")

# =========================
# MAIN PROGRAM LOOP
# =========================
while True:
    print("\n===================================")
    print("  CLINIC QUEUE MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Register Patient")
    print("2. Display Queue")
    print("3. Process Next Patient")
    print("4. Search Patient")
    print("5. Queue Summary")
    print("6. Exit")
    choice = input("\nEnter your choice: ")
    # Menu options
    if choice == "1":
        register_patient()
    elif choice == "2":
        display_queue()
    elif choice == "3":
        process_patient()
    elif choice == "4":
        search_patient()
    elif choice == "5":
        queue_summary()
    elif choice == "6":
        print("\nThank you for using the system.")
        print("Program terminated successfully.")
        break
    else:
        print("\nInvalid choice. Please try again.")