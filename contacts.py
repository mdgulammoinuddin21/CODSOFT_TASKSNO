def add_contact(contacts):
    print("\n----- Add Contact -----")

    name = input("Enter Name: ")

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email,
        "Address": address
    }

    print("Contact added successfully!")


def view_contacts(contacts):
    print("\n----- Contact List -----")

    if not contacts:
        print("No contacts found.")
        return

    print("{:<20} {:<15}".format("Name", "Phone"))
    print("-" * 35)

    for name, details in contacts.items():
        print("{:<20} {:<15}".format(name, details["Phone"]))


def search_contact(contacts):
    print("\n----- Search Contact -----")

    search = input("Enter Name or Phone Number: ")

    found = False

    for name, details in contacts.items():
        if search.lower() == name.lower() or search == details["Phone"]:
            print("\nContact Found")
            print(f"Name    : {name}")
            print(f"Phone   : {details['Phone']}")
            print(f"Email   : {details['Email']}")
            print(f"Address : {details['Address']}")
            found = True
            break

    if not found:
        print("Contact not found.")


def update_contact(contacts):
    print("\n----- Update Contact -----")

    name = input("Enter Contact Name: ")

    if name not in contacts:
        print("Contact not found.")
        return

    print("Leave blank to keep existing value.\n")

    phone = input(f"Phone ({contacts[name]['Phone']}): ")
    email = input(f"Email ({contacts[name]['Email']}): ")
    address = input(f"Address ({contacts[name]['Address']}): ")

    if phone:
        contacts[name]["Phone"] = phone
    if email:
        contacts[name]["Email"] = email
    if address:
        contacts[name]["Address"] = address

    print("Contact updated successfully!")


def delete_contact(contacts):
    print("\n----- Delete Contact -----")

    name = input("Enter Contact Name: ")

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")


def main():
    contacts = {}

    while True:
        print("\n" + "=" * 45)
        print("      CONTACT MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("\nThank you for using Contact Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()