
print("===== LOST AND FOUND SYSTEM =====")

items = []

while True:
    print("\n1. Report Lost Item")
    print("2. Report Found Item")
    print("3. View All Items")
    print("4. Search Item")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter lost item name: ")
        location = input("Where did you lose it? ")
        items.append(["Lost", name, location])
        print("Lost item reported successfully!")

    elif choice == "2":
        name = input("Enter found item name: ")
        location = input("Where did you find it? ")
        items.append(["Found", name, location])
        print("Found item reported successfully!")

    elif choice == "3":
        print("\n--- Item Records ---")
        for item in items:
            print("Status:", item[0])
            print("Item:", item[1])
            print("Location:", item[2])
            print("-------------------")

    elif choice == "4":
        search = input("Enter item name to search: ").lower()
        found = False

        for item in items:
            if search in item[1].lower():
                print("Status:", item[0])
                print("Item:", item[1])
                print("Location:", item[2])
                found = True

        if not found:
            print("Item not found!")

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice!")
