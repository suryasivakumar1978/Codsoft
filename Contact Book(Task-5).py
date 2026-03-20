contacts = []

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        contacts.append(contact)
        print("Contact added successfully")

    elif choice == "2":
        if contacts:
            print("\n--- Contact List ---")
            for i, contact in enumerate(contacts, 1):
                print(f"{i}. {contact['name']} - {contact['phone']}")
        else:
            print("No contacts available")

    elif choice == "3":
        search = input("Enter name or phone number to search: ").lower()
        found = False

        for contact in contacts:
            if search in contact["name"].lower() or search in contact["phone"]:
                print("\nContact Found:")
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])
                print("Address:", contact["address"])
                found = True

        if not found:
            print("Contact not found")

    elif choice == "4":
        search = input("Enter name of contact to update: ").lower()
        found = False

        for contact in contacts:
            if search == contact["name"].lower():
                print("\nEnter new details")
                contact["name"] = input("Enter new name: ")
                contact["phone"] = input("Enter new phone number: ")
                contact["email"] = input("Enter new email: ")
                contact["address"] = input("Enter new address: ")
                print("Contact updated successfully")
                found = True
                break

        if not found:
            print("Contact not found")

    elif choice == "5":
        search = input("Enter name of contact to delete: ").lower()
        found = False

        for contact in contacts:
            if search == contact["name"].lower():
                contacts.remove(contact)
                print("Contact deleted successfully")
                found = True
                break

        if not found:
            print("Contact not found")

    elif choice == "6":
        print("Exiting Contact Book...")
        break

    else:
        print("Invalid choice, please try again")