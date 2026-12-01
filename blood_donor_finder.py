
print("===== BLOOD DONOR FINDER SYSTEM =====")

donors = []

while True:
    print("\n1. Register Donor")
    print("2. View Donors")
    print("3. Search by Blood Group")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter donor name: ")
        blood = input("Enter blood group: ").upper()
        city = input("Enter city: ")
        phone = input("Enter phone number: ")

        donors.append({
            "name": name,
            "blood": blood,
            "city": city,
            "phone": phone
        })

        print("Donor registered successfully!")

    elif choice == "2":
        for donor in donors:
            print("\nName:", donor["name"])
            print("Blood Group:", donor["blood"])
            print("City:", donor["city"])
            print("Phone:", donor["phone"])

    elif choice == "3":
        group = input("Enter required blood group: ").upper()
        found = False

        for donor in donors:
            if donor["blood"] == group:
                print("\nDonor Name:", donor["name"])
                print("City:", donor["city"])
                print("Phone:", donor["phone"])
                found = True

        if not found:
            print("No donor found!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
